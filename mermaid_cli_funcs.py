"""مولّد تلقائياً — مكتبة mermaid_cli لـ APL.

مكتبة mermaid_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mermaid_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MERMAID_CLI_FUNCS = {
    "ميرميد_كلي_رينديرير_ريندير_ميرميد": "mermaid_cli.renderer.render_mermaid",
    "ميرميد_كلي_رينديرير_ريندير_ميرميد_ملف": "mermaid_cli.renderer.render_mermaid_file",
    "ميرميد_كلي_رينديرير_ريندير_ميرميد_ملف_تزامن": "mermaid_cli.renderer.render_mermaid_file_sync",
    "ميرميد_كلي_كلي_تشيك_إعداد_ملف": "mermaid_cli.cli.check_config_file",
    "ميرميد_كلي_كلي_خطأ": "mermaid_cli.cli.error",
    "ميرميد_كلي_كلي_وارن": "mermaid_cli.cli.warn",
}

MERMAID_CLI_CONSTS = {
}

IMPORT_MODULES = ['mermaid_cli', 'mermaid_cli.cli', 'mermaid_cli.renderer']
IMPORT_CHECK = r"(?<![\w.])(?:mermaid_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MERMAID_CLI_HELP = [
    "# mermaid_cli - مكتبة mermaid_cli للغة APL",
]

_MERMAID_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mermaid_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MERMAID_CLI_CONSTS:
        return MERMAID_CLI_CONSTS[word]
    if word in MERMAID_CLI_FUNCS:
        return MERMAID_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MERMAID_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MERMAID_CLI_TOKEN.sub(_mermaid_cli_replace, text)
