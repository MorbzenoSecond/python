
BIBLIOTECA_DE_PROBLEMAS = {
    "eval_usage": {
        "patron": r"(?<!\.)\beval\(.*\)",
        "severidad": "Alto",
        "mensaje": "Uso de la función peligrosa eval().",
        "sugerencia": "Usa ast.literal_eval() si necesitas evaluar strings de forma segura."
    },
    ""
    "": {
        "patron": r"(password|passwd|contraseña)\s*=\s*['\"].+['\"]",
        "severidad": "Medio",
        "mensaje": "Posible credencial expuesta en el código.",
        "sugerencia": "Usa variables de entorno (.env) para manejar secretos."
    },
    "sql_injection": {
        "patron": r"(SELECT|INSERT|UPDATE|DELETE).*(\+|\%|\.format\()",
        "severidad": "Alto",
        "mensaje": "Injeccion de SQL detectada.",
        "sugerencia": "Usa consultas parametrizadas o un ORM para evitar inyecciones de SQL."
    },
    "os_system": {
        "patron": r"os\.system\(.*\)",
        "severidad": "Alto",
        "mensaje": "Uso de os.system() que puede ser peligroso.",
        "sugerencia": "Usa subprocess.run() con argumentos como lista para mayor seguridad."
    },
    "pickle_usage": {
        "patron": r"pickle\.load\(.*\)",
        "severidad": "Medio",
        "mensaje": "Uso de pickle.load() que puede ser inseguro.",
        "sugerencia": "Usa alternativas como json o yaml para serialización segura."
    },
    "subprocess_popen": {
        "patron": r"subprocess\.Popen\(.*\)",
        "severidad": "Alto",
        "mensaje": "Uso de subprocess.Popen() sin manejo adecuado de argumentos.",
        "sugerencia": "Usa subprocess.run() con argumentos como lista para mayor seguridad."
    },
    "xml_parsing": {
        "patron": r"xml\.etree\.ElementTree\.parse\(.*\)",
        "severidad": "Medio",
        "mensaje": "Uso de xml.etree.ElementTree.parse() que puede ser vulnerable a ataques XXE.",
        "sugerencia": "Usa defusedxml para parsear XML de forma segura"
    },
    "insecure_input": {
        "patron": r"\binput\(.*\)",
        "severidad": "bajo",
        "mensaje": "Uso de input() potencialmente inseguro en entornos antiguos.",
        "sugerencia": "Usa Python 3.x donde input() es seguro (trata todo como string)."
    },
    "ssl_disable": {
        "patron": r"verify\s*=\s*False",
        "severidad": "Alto",
        "mensaje": "Desactivación de verificación SSL detectada.",
        "sugerencia": "Establece verify=True para evitar ataques de interceptación (MitM)."
    },
    "flask_debug": {
        "patron": r"debug\s*=\s*True",
        "severidad": "Medio",
        "mensaje": "Modo debug activado en aplicación web.",
        "sugerencia": "Desactiva el modo debug en producción, ya que puede exponer detalles internos del servidor."
    },
    "insecure_hash_md5": {
        "patron": r"hashlib\.md5\(.*\)",
        "severidad": "Alto",
        "mensaje": "Uso de algoritmo de hash MD5 detectado.",
        "sugerencia": "MD5 es vulnerable a colisiones. Usa SHA-256 o superior para integridad y Argon2/bcrypt para contraseñas."
    },
    "bind_all_interfaces": {
        "patron": r"\.run\(.*host=['\"]0\.0\.0\.0['\"].*\)",
        "severidad": "Medio",
        "mensaje": "La aplicación escucha en todas las interfaces (0.0.0.0).",
        "sugerencia": "En producción, vincula la aplicación solo a interfaces específicas o usa un proxy inverso."
    },
    "telnet_usage": {
        "patron": r"\btelnetlib\b",
        "severidad": "Alto",
        "mensaje": "Uso de protocolo Telnet detectado.",
        "sugerencia": "Telnet envía datos en texto plano. Usa SSH (paramiko o fabric) en su lugar."
    },
    "tempfile_mktemp": {
        "patron": r"tempfile\.mktemp\(.*\)",
        "severidad": "Medio",
        "mensaje": "Uso de función insegura tempfile.mktemp().",
        "sugerencia": "Usa tempfile.TemporaryFile() o tempfile.mkstemp() para evitar condiciones de carrera."
    },
    "unsafe_yaml_load": {
        "patron": r"yaml\.load\(",
        "severidad": "Alto",
        "mensaje": "Uso de yaml.load() sin Loader seguro.",
        "sugerencia": "Usa yaml.safe_load() para evitar la ejecución de código arbitrario al deserializar."
    },
    "assert_used": {
        "patron": r"\bassert\s+",
        "severidad": "Bajo",
        "mensaje": "Uso de 'assert' detectado.",
        "sugerencia": "Los asserts se eliminan al optimizar el bytecode (python -O). No los uses para validaciones críticas de seguridad o lógica de negocio."
    },
    "hardcoded_tmp_path": {
        "patron": r"['\"]/tmp/.*['\"]",
        "severidad": "Bajo",
        "mensaje": "Ruta de archivo temporal fija detectada.",
        "sugerencia": "Usa la biblioteca 'tempfile' para generar nombres de archivo únicos y evitar ataques de symlink."
    },
    "logging_variable_injection": {
        "patron": r"logging\.(info|debug|error|warning)\(.*%.*|.*\.format\(.*\).*\)",
        "severidad": "Bajo",
        "mensaje": "Formateo de strings directo en logs.",
        "sugerencia": "Pasa las variables como argumentos (logging.info('msg %s', var)) para que el logger las maneje de forma segura."
    }
}
