"""مولّد تلقائياً — مكتبة distro لـ APL.

توزيعة لينكس.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية distro، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DISTRO_FUNCS = {
    "ديسترو_ديسترو_اسم": "distro.distro.name",
    "ديسترو_ديسترو_بويلد_رقم": "distro.distro.build_number",
    "ديسترو_ديسترو_ديسترو_ريليس_اتر": "distro.distro.distro_release_attr",
    "ديسترو_ديسترو_ديسترو_ريليس_معلومات": "distro.distro.distro_release_info",
    "ديسترو_ديسترو_فيرسيون": "distro.distro.version",
    "ديسترو_ديسترو_فيرسيون_أجزاء": "distro.distro.version_parts",
    "ديسترو_ديسترو_فيرسيون_قاموس": "distro.distro.VersionDict",
    "ديسترو_ديسترو_كودينام": "distro.distro.codename",
    "ديسترو_ديسترو_لسب_ريليس_اتر": "distro.distro.lsb_release_attr",
    "ديسترو_ديسترو_لسب_ريليس_معلومات": "distro.distro.lsb_release_info",
    "ديسترو_ديسترو_ليك": "distro.distro.like",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون": "distro.distro.LinuxDistribution",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_2": "distro.distro.linux_distribution",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_اسم": "distro.distro.LinuxDistribution.name",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_بويلد_رقم": "distro.distro.LinuxDistribution.build_number",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_ديسترو_ريليس_اتر": "distro.distro.LinuxDistribution.distro_release_attr",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_ديسترو_ريليس_معلومات": "distro.distro.LinuxDistribution.distro_release_info",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_فيرسيون": "distro.distro.LinuxDistribution.version",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_فيرسيون_أجزاء": "distro.distro.LinuxDistribution.version_parts",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_كودينام": "distro.distro.LinuxDistribution.codename",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_لسب_ريليس_اتر": "distro.distro.LinuxDistribution.lsb_release_attr",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_لسب_ريليس_معلومات": "distro.distro.LinuxDistribution.lsb_release_info",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_ليك": "distro.distro.LinuxDistribution.like",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_لينوكس_ديستريبوتيون": "distro.distro.LinuxDistribution.linux_distribution",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_ماجور_فيرسيون": "distro.distro.LinuxDistribution.major_version",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_معلومات": "distro.distro.LinuxDistribution.info",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_مينور_فيرسيون": "distro.distro.LinuxDistribution.minor_version",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_وس_ريليس_اتر": "distro.distro.LinuxDistribution.os_release_attr",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_وس_ريليس_معلومات": "distro.distro.LinuxDistribution.os_release_info",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_وسليفيل_معلومات": "distro.distro.LinuxDistribution.oslevel_info",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_ونام_اتر": "distro.distro.LinuxDistribution.uname_attr",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_ونام_معلومات": "distro.distro.LinuxDistribution.uname_info",
    "ديسترو_ديسترو_لينوكس_ديستريبوتيون_يد": "distro.distro.LinuxDistribution.id",
    "ديسترو_ديسترو_ماجور_فيرسيون": "distro.distro.major_version",
    "ديسترو_ديسترو_معلومات": "distro.distro.info",
    "ديسترو_ديسترو_معلومات_قاموس": "distro.distro.InfoDict",
    "ديسترو_ديسترو_مين": "distro.distro.main",
    "ديسترو_ديسترو_مينور_فيرسيون": "distro.distro.minor_version",
    "ديسترو_ديسترو_وس_ريليس_اتر": "distro.distro.os_release_attr",
    "ديسترو_ديسترو_وس_ريليس_معلومات": "distro.distro.os_release_info",
    "ديسترو_ديسترو_ونام_اتر": "distro.distro.uname_attr",
    "ديسترو_ديسترو_ونام_معلومات": "distro.distro.uname_info",
    "ديسترو_ديسترو_يد": "distro.distro.id",
}

DISTRO_CONSTS = {
}

IMPORT_MODULES = ['distro', 'distro.distro']
IMPORT_CHECK = r"(?<![\w.])(?:distro)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DISTRO_HELP = [
    "# distro - توزيعة لينكس",
]

_DISTRO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _distro_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DISTRO_CONSTS:
        return DISTRO_CONSTS[word]
    if word in DISTRO_FUNCS:
        return DISTRO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DISTRO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DISTRO_TOKEN.sub(_distro_replace, text)
