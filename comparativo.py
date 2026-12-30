"""A tabela que compara o Nicska com outros apps de shot timer.

Regra: cada célula repete o que a página oficial do app informa na data de CONSULTA. O que a página não diz é "ni" (não informado), nunca "não".
Ao atualizar, releia todas as páginas e troque a data.
"""

CONSULTA = {"pt": "29/12/2026", "en": "December 29, 2026", "es": "29/12/2026"}
PLAY = "https://play.google.com/store/apps/details?id="
APPS = (
    ("Nicska", None),
    ("IPSC Tracker", "com.ipsctracker"),
    ("Shot Timer: Dry Fire & Par", "app.shottimer"),
    ("PlinkPal", "com.caliyatech.plinkpal"),
    ("TILAS", "de.tilas.app"),
    ("Drills", "udtech.drills"),
)

# Uma linha por critério; as células seguem a ordem de APPS e são chaves de FRASES.
LINHAS = (
    ("preco", ("gratis", "sem_compras", "pro", "compras", "gratis", "assinatura")),
    ("aberto", ("mit", "ni", "ni", "ni", "ni", "ni")),
    ("anuncios", ("sem", "sem", "sem", "ni", "sem", "sem")),
    ("conta", ("sem", "sem", "sem", "ni", "sem", "ni")),
    ("internet", ("sem_permissao", "local", "offline", "principal_offline", "parcial", "nuvem")),
    ("microfone", ("sim", "sim", "sim", "sim", "sim", "video_ou_timer")),
    ("par", ("sim", "sim", "sim", "sim", "sim", "ni")),
    ("hf", ("sim", "sim", "no_pro", "sim", "sim", "sim")),
    ("video", ("com_tempos", "grava", "ni", "ni", "ni", "com_tempos")),
    ("relogio", ("nao", "ni", "ni", "wear", "garmin_wear", "ni")),
    ("timer_bt", ("nao", "ni", "ni", "ni", "ni", "sg")),
    ("play", ("ainda_nao", "sim", "sim", "sim", "sim", "sim")),
)

TEXTOS = {
    "pt": {
        "nav": "Comparar", "titulo": "Gratuito e de código aberto", "criterio": "Critério", "faixa": "Tabela comparativa: role para os lados",
        "intro": "Tudo no Nicska é grátis, sem versão paga, e o código está no GitHub para quem quiser ler, mudar ou contribuir. Veja como ele se compara a outros apps de shot timer, inclusive no que eles têm e o Nicska ainda não.",
        "nota": "“Não informado”: a página do app na Google Play não diz. Fonte: a página oficial de cada app (o nome do app leva a ela), consultada em {data}. Se algo mudou ou está errado, avise: ",
        "linhas": {"preco": "Preço", "aberto": "Código aberto", "anuncios": "Anúncios", "conta": "Cadastro", "internet": "Internet e dados", "microfone": "Detecta tiros pelo microfone", "par": "Par time", "hf": "Hit factor", "video": "Vídeo", "relogio": "App de relógio", "timer_bt": "Timer Bluetooth externo", "play": "Na Google Play"},
        "frases": {"gratis": "Grátis", "sem_compras": "Grátis, sem compras", "pro": "Grátis; Pro em compra única", "compras": "Grátis, com compras no app", "assinatura": "Grátis; assinatura para os recursos premium", "mit": "Sim (MIT)", "ni": "Não informado", "sem": "Sem", "sem_permissao": "Nem pede a permissão de internet", "local": "Dados só no aparelho", "offline": "Não precisa de internet", "principal_offline": "Principais recursos sem internet", "parcial": "Sem sinal no estande; online em rankings e feedback", "nuvem": "Estatísticas e vídeos na nuvem", "sim": "Sim", "nao": "Não", "video_ou_timer": "Pelo áudio de vídeos ou por timer da marca", "no_pro": "No Pro", "com_tempos": "Com os tempos por cima", "grava": "Grava e revisa", "wear": "Wear OS", "garmin_wear": "Garmin e Wear OS", "sg": "Sim (Shooters Global)", "ainda_nao": "Ainda não (APK no GitHub)"},
    },
    "en": {
        "nav": "Compare", "titulo": "Free and open source", "criterio": "Criterion", "faixa": "Comparison table: scroll sideways",
        "intro": "Everything in Nicska is free, with no paid version, and the code is on GitHub for anyone to read, change or contribute. See how it compares with other shot timer apps, including what they have and Nicska does not yet.",
        "nota": "“Not stated”: the app's Google Play page does not say. Source: each app's official page (the app's name links to it), checked on {data}. If something changed or is wrong, tell us: ",
        "linhas": {"preco": "Price", "aberto": "Open source", "anuncios": "Ads", "conta": "Sign-up", "internet": "Internet and data", "microfone": "Detects shots by microphone", "par": "Par time", "hf": "Hit factor", "video": "Video", "relogio": "Watch app", "timer_bt": "External Bluetooth timer", "play": "On Google Play"},
        "frases": {"gratis": "Free", "sem_compras": "Free, no purchases", "pro": "Free; one-time Pro purchase", "compras": "Free, with in-app purchases", "assinatura": "Free; subscription for premium features", "mit": "Yes (MIT)", "ni": "Not stated", "sem": "None", "sem_permissao": "Does not even ask for internet permission", "local": "Data stays on the device", "offline": "No internet needed", "principal_offline": "Core features work offline", "parcial": "Works without signal; online for rankings and feedback", "nuvem": "Stats and videos in the cloud", "sim": "Yes", "nao": "No", "video_ou_timer": "From video audio or the brand's timer", "no_pro": "In Pro", "com_tempos": "With times overlaid", "grava": "Records and reviews", "wear": "Wear OS", "garmin_wear": "Garmin and Wear OS", "sg": "Yes (Shooters Global)", "ainda_nao": "Not yet (APK on GitHub)"},
    },
    "es": {
        "nav": "Comparar", "titulo": "Gratuito y de código abierto", "criterio": "Criterio", "faixa": "Tabla comparativa: desplázate a los lados",
        "intro": "Todo en Nicska es gratis, sin versión de pago, y el código está en GitHub para quien quiera leerlo, cambiarlo o contribuir. Mira cómo se compara con otras apps de shot timer, también en lo que ellas tienen y Nicska todavía no.",
        "nota": "“No informado”: la página de la app en Google Play no lo dice. Fuente: la página oficial de cada app (el nombre de la app lleva a ella), consultada el {data}. Si algo cambió o está mal, avísanos: ",
        "linhas": {"preco": "Precio", "aberto": "Código abierto", "anuncios": "Anuncios", "conta": "Registro", "internet": "Internet y datos", "microfone": "Detecta disparos por el micrófono", "par": "Par time", "hf": "Hit factor", "video": "Video", "relogio": "App para reloj", "timer_bt": "Timer Bluetooth externo", "play": "En Google Play"},
        "frases": {"gratis": "Gratis", "sem_compras": "Gratis, sin compras", "pro": "Gratis; Pro en compra única", "compras": "Gratis, con compras en la app", "assinatura": "Gratis; suscripción para funciones premium", "mit": "Sí (MIT)", "ni": "No informado", "sem": "Sin", "sem_permissao": "Ni siquiera pide permiso de internet", "local": "Datos solo en el dispositivo", "offline": "No necesita internet", "principal_offline": "Funciones principales sin internet", "parcial": "Funciona sin señal; en línea para rankings y comentarios", "nuvem": "Estadísticas y videos en la nube", "sim": "Sí", "nao": "No", "video_ou_timer": "Por el audio de videos o con un timer de la marca", "no_pro": "En Pro", "com_tempos": "Con los tiempos encima", "grava": "Graba y revisa", "wear": "Wear OS", "garmin_wear": "Garmin y Wear OS", "sg": "Sí (Shooters Global)", "ainda_nao": "Todavía no (APK en GitHub)"},
    },
}

# O estado de cada frase, mostrado com ícone: "ok" (pronto ou vantagem), "meio" (parcial, pago ou depende), "nao" (não tem) e "ni" (não informado).
ESTADOS = {
    **dict.fromkeys(("gratis", "sem_compras", "mit", "sem", "sem_permissao", "local", "offline", "sim", "com_tempos", "wear", "garmin_wear", "sg"), "ok"),
    **dict.fromkeys(("pro", "compras", "assinatura", "principal_offline", "parcial", "nuvem", "video_ou_timer", "no_pro", "grava"), "meio"),
    **dict.fromkeys(("nao", "ainda_nao"), "nao"),
    "ni": "ni",
}

# A última linha, na ordem de APPS: o perfil de quem aproveita melhor cada app, tirado do que a página dele destaca.
QUANDO = {
    "pt": {"titulo": "Quando faz mais sentido", "legenda": ("pronto ou vantagem", "parcial, pago ou depende", "não tem", "não informado"), "apps": (
        "Você quer tudo grátis, código aberto e nada saindo do aparelho.", "Você quer um timer grátis, com par time que funciona sem nenhuma permissão.",
        "Você quer histórico e CSV pagando uma vez só.", "Você treina com laser ou quer usar o relógio.",
        "Você atira provas alemãs (BDMP, DSB, BDS) e quer um caderno de tiro.", "Você tem equipamento Shooters Global ou quer criar pistas.")},
    "en": {"titulo": "When it fits best", "legenda": ("ready or an advantage", "partial, paid or depends", "not available", "not stated"), "apps": (
        "You want everything free, open source and nothing leaving your device.", "You want a free timer, with a par time that works with no permission at all.",
        "You want history and CSV with a single payment.", "You train with a laser or want to use your watch.",
        "You shoot German disciplines (BDMP, DSB, BDS) and want a shooting log.", "You own Shooters Global gear or want to design stages.")},
    "es": {"titulo": "Cuándo conviene", "legenda": ("listo o ventaja", "parcial, de pago o depende", "no tiene", "no informado"), "apps": (
        "Quieres todo gratis, código abierto y que nada salga del dispositivo.", "Quieres un timer gratis, con par time que funciona sin ningún permiso.",
        "Quieres historial y CSV pagando una sola vez.", "Entrenas con láser o quieres usar el reloj.",
        "Tiras pruebas alemanas (BDMP, DSB, BDS) y quieres un cuaderno de tiro.", "Tienes equipo Shooters Global o quieres diseñar pistas.")},
}
