"""مولّد تلقائياً — مكتبة auditwheel لـ APL.

فحص حزم wheel.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية auditwheel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUDITWHEEL_FUNCS = {
    "أوديت_ويل_ارتشيتيكتور_ارتشيتيكتور": "auditwheel.architecture.Architecture",
    "أوديت_ويل_ارتشيتيكتور_ارتشيتيكتور_ديتيكت": "auditwheel.architecture.Architecture.detect",
    "أوديت_ويل_ارتشيتيكتور_ارتشيتيكتور_يس_سوبسيت": "auditwheel.architecture.Architecture.is_subset",
    "أوديت_ويل_ارتشيتيكتور_ارتشيتيكتور_يس_سوبيرسيت": "auditwheel.architecture.Architecture.is_superset",
    "أوديت_ويل_باتشير_يلف_باتشير": "auditwheel.patcher.ElfPatcher",
    "أوديت_ويل_باتشير_يلف_باتشير_ابلي_وبداتيس": "auditwheel.patcher.ElfPatcher.apply_updates",
    "أوديت_ويل_باتشير_يلف_باتشير_احذف_نيديد": "auditwheel.patcher.ElfPatcher.remove_needed",
    "أوديت_ويل_باتشير_يلف_باتشير_امسح_رباث": "auditwheel.patcher.ElfPatcher.clear_rpath",
    "أوديت_ويل_باتشير_يلف_باتشير_جلب_باتشير": "auditwheel.patcher.ElfPatcher.get_patcher",
    "أوديت_ويل_باتشير_يلف_باتشير_جلب_رباث": "auditwheel.patcher.ElfPatcher.get_rpath",
    "أوديت_ويل_باتشير_يلف_باتشير_جلب_رباث_ديريكت": "auditwheel.patcher.ElfPatcher.get_rpath_direct",
    "أوديت_ويل_باتشير_يلف_باتشير_حدّث_يلف_مسار": "auditwheel.patcher.ElfPatcher.update_elf_path",
    "أوديت_ويل_باتشير_يلف_باتشير_ريبلاك_نيديد": "auditwheel.patcher.ElfPatcher.replace_needed",
    "أوديت_ويل_باتشير_يلف_باتشير_ضبط_رباث": "auditwheel.patcher.ElfPatcher.set_rpath",
    "أوديت_ويل_باتشير_يلف_باتشير_ضبط_سونام": "auditwheel.patcher.ElfPatcher.set_soname",
    "أوديت_ويل_باتشير_يلف_حدّث_معلومات": "auditwheel.patcher.ElfUpdateInfo",
    "أوديت_ويل_بوليسي_بوليسي": "auditwheel.policy.Policy",
    "أوديت_ويل_بوليسي_جلب_ريبلاك_بلاتفورمس": "auditwheel.policy.get_replace_platforms",
    "أوديت_ويل_بوليسي_وهيل_بوليسيس": "auditwheel.policy.WheelPolicies",
    "أوديت_ويل_بوليسي_وهيل_بوليسيس_جلب_بوليسي_حسب_اسم": "auditwheel.policy.WheelPolicies.get_policy_by_name",
    "أوديت_ويل_بوليسي_وهيل_بوليسيس_فيرسيونيد_سيمبولس_بوليسي": "auditwheel.policy.WheelPolicies.versioned_symbols_policy",
    "أوديت_ويل_بوليسي_وهيل_بوليسيس_لدتري_يكستيرنال_ريفيرينسيس": "auditwheel.policy.WheelPolicies.lddtree_external_references",
    "أوديت_ويل_بوليسي_يكستيرنال_ريفيرينك": "auditwheel.policy.ExternalReference",
    "أوديت_ويل_تمبديرس_ين_تيمبوراري_ديريكتوري": "auditwheel.tmpdirs.InTemporaryDirectory",
    "أوديت_ويل_تمبديرس_ين_جيفين_ديريكتوري": "auditwheel.tmpdirs.InGivenDirectory",
    "أوديت_ويل_تولس_اضمم_2_دير": "auditwheel.tools.zip2dir",
    "أوديت_ويل_تولس_تاربز_2_تودير": "auditwheel.tools.tarbz2todir",
    "أوديت_ويل_تولس_دير_2_اضمم": "auditwheel.tools.dir2zip",
    "أوديت_ويل_تولس_فريد_حسب_فهرس": "auditwheel.tools.unique_by_index",
    "أوديت_ويل_تولس_والك": "auditwheel.tools.walk",
    "أوديت_ويل_تولس_يس_سوبدير": "auditwheel.tools.is_subdir",
    "أوديت_ويل_تولس_ينفيرونمينت_افتراضي": "auditwheel.tools.EnvironmentDefault",
    "أوديت_ويل_جسون_دومبس": "auditwheel.json.dumps",
    "أوديت_ويل_جينيريكبكجكتكس_ين_جينيريك_بكج_كتكس": "auditwheel.genericpkgctx.InGenericPkgCtx",
    "أوديت_ويل_خطأ_اوديتوهيل_خطأ": "auditwheel.error.AuditwheelError",
    "أوديت_ويل_خطأ_نون_بلاتفورم_وهيل_خطأ": "auditwheel.error.NonPlatformWheelError",
    "أوديت_ويل_خطأ_وهيل_تولس_خطأ": "auditwheel.error.WheelToolsError",
    "أوديت_ويل_خطأ_ينفاليد_ليبك_خطأ": "auditwheel.error.InvalidLibcError",
    "أوديت_ويل_خيارات_الو_بور_بيثون_وهيل": "auditwheel.options.allow_pure_python_wheel",
    "أوديت_ويل_خيارات_ديسابل_يسا_تشيك": "auditwheel.options.disable_isa_check",
    "أوديت_ويل_خيارات_لدباثس": "auditwheel.options.ldpaths",
    "أوديت_ويل_ريبير_ألحق_رباث_ويثين_وهيل": "auditwheel.repair.append_rpath_within_wheel",
    "أوديت_ويل_ريبير_ريبير_وهيل": "auditwheel.repair.repair_wheel",
    "أوديت_ويل_ريبير_ستريب_سيمبولس": "auditwheel.repair.strip_symbols",
    "أوديت_ويل_ريبير_كوبيليب": "auditwheel.repair.copylib",
    "أوديت_ويل_سبومس_إنشاء_سبوم_فور_وهيل": "auditwheel.sboms.create_sbom_for_wheel",
    "أوديت_ويل_كونداتولس_ين_كوندا_بكج": "auditwheel.condatools.InCondaPkg",
    "أوديت_ويل_كونداتولس_ين_كوندا_بكج_كتكس": "auditwheel.condatools.InCondaPkgCtx",
    "أوديت_ويل_كونداتولس_ين_كوندا_بكج_كتكس_تكرار_فيليس": "auditwheel.condatools.InCondaPkgCtx.iter_files",
    "أوديت_ويل_لدتري_بارس_لد_باثس": "auditwheel.lddtree.parse_ld_paths",
    "أوديت_ويل_لدتري_بلاتفورم": "auditwheel.lddtree.Platform",
    "أوديت_ويل_لدتري_بلاتفورم_يس_كومباتيبل": "auditwheel.lddtree.Platform.is_compatible",
    "أوديت_ويل_لدتري_جد_ليب": "auditwheel.lddtree.find_lib",
    "أوديت_ويل_لدتري_ديدوب": "auditwheel.lddtree.dedupe",
    "أوديت_ويل_لدتري_ديناميك_ليبراري": "auditwheel.lddtree.DynamicLibrary",
    "أوديت_ويل_لدتري_ديناميك_يكسيكوتابل": "auditwheel.lddtree.DynamicExecutable",
    "أوديت_ويل_لدتري_ريدلينك": "auditwheel.lddtree.readlink",
    "أوديت_ويل_لدتري_لد": "auditwheel.lddtree.ldd",
    "أوديت_ويل_لدتري_لد_باثس_فروم_ارج": "auditwheel.lddtree.ld_paths_from_arg",
    "أوديت_ويل_لدتري_نورمباث": "auditwheel.lddtree.normpath",
    "أوديت_ويل_ليبك_ليبك": "auditwheel.libc.Libc",
    "أوديت_ويل_ليبك_ليبك_جلب_كورينت_فيرسيون": "auditwheel.libc.Libc.get_current_version",
    "أوديت_ويل_ليبك_ليبك_ديتيكت": "auditwheel.libc.Libc.detect",
    "أوديت_ويل_ليبك_ليبك_فيرسيون": "auditwheel.libc.LibcVersion",
    "أوديت_ويل_مين_ريبير_كونفيجور_بارسير": "auditwheel.main_repair.configure_parser",
    "أوديت_ويل_مين_ريبير_يكسيكوت": "auditwheel.main_repair.execute",
    "أوديت_ويل_مين_شو_برينتب": "auditwheel.main_show.printp",
    "أوديت_ويل_مين_شو_كونفيجور_بارسير": "auditwheel.main_show.configure_parser",
    "أوديت_ويل_مين_شو_يكسيكوت": "auditwheel.main_show.execute",
    "أوديت_ويل_مين_لدتري_كونفيجور_سوبارسير": "auditwheel.main_lddtree.configure_subparser",
    "أوديت_ويل_مين_لدتري_يكسيكوت": "auditwheel.main_lddtree.execute",
    "أوديت_ويل_مين_مين": "auditwheel.main.main",
    "أوديت_ويل_هاشفيل_هاشفيل": "auditwheel.hashfile.hashfile",
    "أوديت_ويل_وهيل_ابي_اناليز_وهيل_ابي": "auditwheel.wheel_abi.analyze_wheel_abi",
    "أوديت_ويل_وهيل_ابي_جلب_سيمبول_بوليسيس": "auditwheel.wheel_abi.get_symbol_policies",
    "أوديت_ويل_وهيل_ابي_جلب_فيرسيونيد_سيمبولس": "auditwheel.wheel_abi.get_versioned_symbols",
    "أوديت_ويل_وهيل_ابي_جلب_يكستيرنال_ليبس": "auditwheel.wheel_abi.get_external_libs",
    "أوديت_ويل_وهيل_ابي_حدّث": "auditwheel.wheel_abi.update",
    "أوديت_ويل_وهيل_ابي_وهيل_اب_I_معلومات": "auditwheel.wheel_abi.WheelAbIInfo",
    "أوديت_ويل_وهيل_ابي_وهيل_يلف_بيانات": "auditwheel.wheel_abi.WheelElfData",
    "أوديت_ويل_وهيلتولس_أضف_بلاتفورمس": "auditwheel.wheeltools.add_platforms",
    "أوديت_ويل_وهيلتولس_اندرويد_ابي_ليفيل": "auditwheel.wheeltools.android_api_level",
    "أوديت_ويل_وهيلتولس_جلب_وهيل_ارتشيتيكتور": "auditwheel.wheeltools.get_wheel_architecture",
    "أوديت_ويل_وهيلتولس_جلب_وهيل_بلاتفورمس": "auditwheel.wheeltools.get_wheel_platforms",
    "أوديت_ويل_وهيلتولس_جلب_وهيل_ليبك": "auditwheel.wheeltools.get_wheel_libc",
    "أوديت_ويل_وهيلتولس_ريوريت_ريكورد": "auditwheel.wheeltools.rewrite_record",
    "أوديت_ويل_وهيلتولس_ين_وهيل": "auditwheel.wheeltools.InWheel",
    "أوديت_ويل_وهيلتولس_ين_وهيل_كتكس": "auditwheel.wheeltools.InWheelCtx",
    "أوديت_ويل_وهيلتولس_ين_وهيل_كتكس_تكرار_فيليس": "auditwheel.wheeltools.InWheelCtx.iter_files",
    "أوديت_ويل_يلفوتيلس_جلب_ونديفينيد_سيمبولس": "auditwheel.elfutils.get_undefined_symbols",
    "أوديت_ويل_يلفوتيلس_صفّي_ونديفينيد_سيمبولس": "auditwheel.elfutils.filter_undefined_symbols",
    "أوديت_ويل_يلفوتيلس_يلف_اقرأ_دت_نيديد": "auditwheel.elfutils.elf_read_dt_needed",
    "أوديت_ويل_يلفوتيلس_يلف_جد_فيرسيونيد_سيمبولس": "auditwheel.elfutils.elf_find_versioned_symbols",
    "أوديت_ويل_يلفوتيلس_يلف_جد_وكس_2_سيمبولس": "auditwheel.elfutils.elf_find_ucs2_symbols",
    "أوديت_ويل_يلفوتيلس_يلف_ريفيرينسيس_بيفب_جبوف": "auditwheel.elfutils.elf_references_pyfpe_jbuf",
    "أوديت_ويل_يلفوتيلس_يلف_ملف_صفّي": "auditwheel.elfutils.elf_file_filter",
    "أوديت_ويل_يلفوتيلس_يلف_يس_بيثون_يكستينسيون": "auditwheel.elfutils.elf_is_python_extension",
}

AUDITWHEEL_CONSTS = {
    "أوديت_ويل_باتشير_TYPE_تشيكينج": "auditwheel.patcher.TYPE_CHECKING",
    "أوديت_ويل_بوليسي_TYPE_تشيكينج": "auditwheel.policy.TYPE_CHECKING",
    "أوديت_ويل_تمبديرس_TYPE_تشيكينج": "auditwheel.tmpdirs.TYPE_CHECKING",
    "أوديت_ويل_تولس_TYPE_تشيكينج": "auditwheel.tools.TYPE_CHECKING",
    "أوديت_ويل_جينيريكبكجكتكس_TYPE_تشيكينج": "auditwheel.genericpkgctx.TYPE_CHECKING",
    "أوديت_ويل_خيارات_TYPE_تشيكينج": "auditwheel.options.TYPE_CHECKING",
    "أوديت_ويل_ريبير_TYPE_تشيكينج": "auditwheel.repair.TYPE_CHECKING",
    "أوديت_ويل_سبومس_TYPE_تشيكينج": "auditwheel.sboms.TYPE_CHECKING",
    "أوديت_ويل_كونداتولس_TYPE_تشيكينج": "auditwheel.condatools.TYPE_CHECKING",
    "أوديت_ويل_مين_شو_TYPE_تشيكينج": "auditwheel.main_show.TYPE_CHECKING",
    "أوديت_ويل_مين_لدتري_TYPE_تشيكينج": "auditwheel.main_lddtree.TYPE_CHECKING",
    "أوديت_ويل_وهيل_ابي_TYPE_تشيكينج": "auditwheel.wheel_abi.TYPE_CHECKING",
    "أوديت_ويل_وهيلتولس_TYPE_تشيكينج": "auditwheel.wheeltools.TYPE_CHECKING",
    "أوديت_ويل_يلفوتيلس_TYPE_تشيكينج": "auditwheel.elfutils.TYPE_CHECKING",
}

IMPORT_MODULES = ['auditwheel', 'auditwheel.architecture', 'auditwheel.condatools', 'auditwheel.elfutils', 'auditwheel.error', 'auditwheel.genericpkgctx', 'auditwheel.hashfile', 'auditwheel.json', 'auditwheel.lddtree', 'auditwheel.libc', 'auditwheel.main', 'auditwheel.main_lddtree', 'auditwheel.main_repair', 'auditwheel.main_show', 'auditwheel.options', 'auditwheel.patcher', 'auditwheel.policy', 'auditwheel.repair', 'auditwheel.sboms', 'auditwheel.tmpdirs', 'auditwheel.tools', 'auditwheel.wheel_abi', 'auditwheel.wheeltools']
IMPORT_CHECK = r"(?<![\w.])(?:auditwheel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUDITWHEEL_HELP = [
    "# auditwheel - فحص حزم wheel",
]

_AUDITWHEEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _auditwheel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUDITWHEEL_CONSTS:
        return AUDITWHEEL_CONSTS[word]
    if word in AUDITWHEEL_FUNCS:
        return AUDITWHEEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUDITWHEEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUDITWHEEL_TOKEN.sub(_auditwheel_replace, text)
