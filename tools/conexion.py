"""Conexión a MongoDB con diagnóstico cuando el clúster no responde.

Uso desde un notebook en la raíz del taller:

    from tools.conexion import conectar
    client = conectar(tz_aware=True)

Con asyncio, `client = await conectar_async()` devuelve un AsyncMongoClient.

Si el ping falla, `conectar` explica la causa probable: clúster en pausa o
reanudándose, IP fuera de Network Access, o un host que no existe en DNS.
Para confirmar una pausa usa el Atlas CLI, si está instalado y con sesión
iniciada (`atlas auth login`). Los mensajes nunca incluyen credenciales.
"""

import json
import os
import shutil
import socket
import subprocess

import dns.resolver
from dotenv import load_dotenv
from pymongo import AsyncMongoClient, MongoClient
from pymongo.errors import ServerSelectionTimeoutError


def leer_uri(uri=None):
    """Devuelve `uri` o, si falta, MONGODB_URI del entorno o del archivo .env."""
    if uri is None:
        load_dotenv(".env")
        uri = os.getenv("MONGODB_URI")
    if not uri:
        raise RuntimeError("Definí MONGODB_URI en el entorno o en .env y repetí esta celda.")
    return uri


def conectar(uri=None, serverSelectionTimeoutMS=10_000, **opciones):
    """Devuelve un MongoClient verificado con ping.

    Sin `uri`, lee MONGODB_URI del entorno o del archivo .env del directorio
    actual. Las opciones extra se pasan a MongoClient.
    """
    uri = leer_uri(uri)
    client = MongoClient(uri, serverSelectionTimeoutMS=serverSelectionTimeoutMS, **opciones)
    try:
        client.admin.command("ping")
    except ServerSelectionTimeoutError:
        client.close()
        raise RuntimeError(diagnosticar(uri)) from None
    return client


async def conectar_async(uri=None, serverSelectionTimeoutMS=10_000, **opciones):
    """Igual que `conectar`, pero devuelve un AsyncMongoClient para código con asyncio."""
    uri = leer_uri(uri)
    client = AsyncMongoClient(uri, serverSelectionTimeoutMS=serverSelectionTimeoutMS, **opciones)
    try:
        await client.admin.command("ping")
    except ServerSelectionTimeoutError:
        await client.close()
        raise RuntimeError(diagnosticar(uri)) from None
    return client


def hosts_de(uri):
    """Devuelve si la URI es SRV y sus hosts, sin credenciales."""
    resto = uri.split("://", 1)[1]
    hosts = resto.split("/", 1)[0].split("?", 1)[0].rsplit("@", 1)[-1]
    return uri.startswith("mongodb+srv://"), hosts.split(",")


def nodos(uri):
    """Lista (host, puerto) de cada nodo, resolviendo el registro SRV si hace falta."""
    es_srv, hosts = hosts_de(uri)
    if es_srv:
        registros = dns.resolver.resolve(f"_mongodb._tcp.{hosts[0]}", "SRV", lifetime=5)
        return [(str(r.target).rstrip("."), r.port) for r in registros]
    return [(h.split(":")[0], int(h.split(":")[1]) if ":" in h else 27017) for h in hosts]


def acepta_tcp(host, puerto):
    try:
        socket.create_connection((host, puerto), timeout=3).close()
        return True
    except OSError:
        return False


def atlas_cli(*args):
    """Ejecuta un comando de lectura del Atlas CLI. Devuelve None si falla."""
    try:
        r = subprocess.run(["atlas", *args, "--output", "json"],
                           capture_output=True, text=True, timeout=30)
        return json.loads(r.stdout) if r.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired, ValueError):
        return None


def estado_en_atlas(host):
    """Busca el clúster del host con el Atlas CLI. Devuelve None si no hay CLI o sesión."""
    if not shutil.which("atlas"):
        return None
    proyectos = atlas_cli("projects", "list")
    if proyectos is None:
        return None
    for proyecto in proyectos.get("results", []):
        clusters = atlas_cli("clusters", "list", "--projectId", proyecto["id"]) or {}
        for c in clusters.get("results", []):
            if host in json.dumps(c.get("connectionStrings", {})):
                region = c.get("replicationSpecs", [{}])[0].get("regionConfigs", [{}])[0]
                return {"nombre": c["name"], "pausado": c.get("paused", False),
                        "estado": c.get("stateName"),
                        "tier": region.get("electableSpecs", {}).get("instanceSize", "?")}
    return None


def diagnosticar(uri):
    """Explica por qué no responde el clúster de la URI."""
    host = hosts_de(uri)[1][0]
    atlas = estado_en_atlas(host)
    if atlas and atlas["pausado"]:
        return (f"El clúster {atlas['nombre']} ({atlas['tier']}) está en pausa. "
                "Reanudalo en Atlas con el botón Resume, esperá a que figure como activo "
                "y repetí esta celda.")
    if atlas and atlas["estado"] != "IDLE":
        return (f"El clúster {atlas['nombre']} está en estado {atlas['estado']}. Si lo acabás "
                "de reanudar, esperá unos minutos y repetí esta celda.")
    try:
        lista = nodos(uri)
    except Exception:
        return f"No se pudo resolver {host} en DNS. Revisá la URI o si el clúster todavía existe."
    if not any(acepta_tcp(h, p) for h, p in lista):
        if atlas:
            return (f"El clúster {atlas['nombre']} está activo, pero ningún nodo acepta "
                    "conexiones. Agregá tu IP en Network Access.")
        return ("Ningún nodo acepta conexiones. El clúster puede estar en pausa o tu IP no "
                "figura en Network Access. Para saber cuál es, iniciá sesión con "
                "`atlas auth login` y repetí esta celda, o revisá el clúster en Atlas.")
    return ("Los nodos aceptan conexiones, pero no se encontró un primario. Revisá en Atlas "
            "el estado del clúster y las opciones TLS de la URI.")
