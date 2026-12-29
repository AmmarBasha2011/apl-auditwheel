Last updated: 2026-12-02

# مكتبة auditwheel للغة APL

فحص حزم wheel. كلمات عربية للغة APL تلف حزمة Python الحقيقية `auditwheel`.

## التثبيت

```
عمار مكتبة تحميل auditwheel
```

أو من داخل مشروعك:

```apl
استورد auditwheel
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `auditwheel`، فلازم تكون متسطبة:

```
pip install auditwheel
```

## الكلمات اللي بتضيفها

**111 عنصراً عربياً** (الدوال: 97، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `أوديت_ويل_ارتشيتيكتور_ارتشيتيكتور` | `auditwheel.architecture.Architecture` | دالة |
| `أوديت_ويل_ارتشيتيكتور_ارتشيتيكتور_ديتيكت` | `auditwheel.architecture.Architecture.detect` | دالة |
| `أوديت_ويل_ارتشيتيكتور_ارتشيتيكتور_يس_سوبسيت` | `auditwheel.architecture.Architecture.is_subset` | دالة |
| `أوديت_ويل_ارتشيتيكتور_ارتشيتيكتور_يس_سوبيرسيت` | `auditwheel.architecture.Architecture.is_superset` | دالة |
| `أوديت_ويل_باتشير_يلف_باتشير` | `auditwheel.patcher.ElfPatcher` | دالة |
| `أوديت_ويل_باتشير_يلف_باتشير_ابلي_وبداتيس` | `auditwheel.patcher.ElfPatcher.apply_updates` | دالة |
| `أوديت_ويل_باتشير_يلف_باتشير_احذف_نيديد` | `auditwheel.patcher.ElfPatcher.remove_needed` | دالة |
| `أوديت_ويل_باتشير_يلف_باتشير_امسح_رباث` | `auditwheel.patcher.ElfPatcher.clear_rpath` | دالة |
| `أوديت_ويل_باتشير_يلف_باتشير_جلب_باتشير` | `auditwheel.patcher.ElfPatcher.get_patcher` | دالة |
| `أوديت_ويل_باتشير_يلف_باتشير_جلب_رباث` | `auditwheel.patcher.ElfPatcher.get_rpath` | دالة |
| `أوديت_ويل_باتشير_يلف_باتشير_جلب_رباث_ديريكت` | `auditwheel.patcher.ElfPatcher.get_rpath_direct` | دالة |
| `أوديت_ويل_باتشير_يلف_باتشير_حدّث_يلف_مسار` | `auditwheel.patcher.ElfPatcher.update_elf_path` | دالة |
| `أوديت_ويل_باتشير_يلف_باتشير_ريبلاك_نيديد` | `auditwheel.patcher.ElfPatcher.replace_needed` | دالة |
| `أوديت_ويل_باتشير_يلف_باتشير_ضبط_رباث` | `auditwheel.patcher.ElfPatcher.set_rpath` | دالة |
| `أوديت_ويل_باتشير_يلف_باتشير_ضبط_سونام` | `auditwheel.patcher.ElfPatcher.set_soname` | دالة |
| `أوديت_ويل_باتشير_يلف_حدّث_معلومات` | `auditwheel.patcher.ElfUpdateInfo` | دالة |
| `أوديت_ويل_بوليسي_بوليسي` | `auditwheel.policy.Policy` | دالة |
| `أوديت_ويل_بوليسي_جلب_ريبلاك_بلاتفورمس` | `auditwheel.policy.get_replace_platforms` | دالة |
| `أوديت_ويل_بوليسي_وهيل_بوليسيس` | `auditwheel.policy.WheelPolicies` | دالة |
| `أوديت_ويل_بوليسي_وهيل_بوليسيس_جلب_بوليسي_حسب_اسم` | `auditwheel.policy.WheelPolicies.get_policy_by_name` | دالة |
| `أوديت_ويل_بوليسي_وهيل_بوليسيس_فيرسيونيد_سيمبولس_بوليسي` | `auditwheel.policy.WheelPolicies.versioned_symbols_policy` | دالة |
| `أوديت_ويل_بوليسي_وهيل_بوليسيس_لدتري_يكستيرنال_ريفيرينسيس` | `auditwheel.policy.WheelPolicies.lddtree_external_references` | دالة |
| `أوديت_ويل_بوليسي_يكستيرنال_ريفيرينك` | `auditwheel.policy.ExternalReference` | دالة |
| `أوديت_ويل_تمبديرس_ين_تيمبوراري_ديريكتوري` | `auditwheel.tmpdirs.InTemporaryDirectory` | دالة |
| `أوديت_ويل_تمبديرس_ين_جيفين_ديريكتوري` | `auditwheel.tmpdirs.InGivenDirectory` | دالة |
| `أوديت_ويل_تولس_اضمم_2_دير` | `auditwheel.tools.zip2dir` | دالة |
| `أوديت_ويل_تولس_تاربز_2_تودير` | `auditwheel.tools.tarbz2todir` | دالة |
| `أوديت_ويل_تولس_دير_2_اضمم` | `auditwheel.tools.dir2zip` | دالة |
| `أوديت_ويل_تولس_فريد_حسب_فهرس` | `auditwheel.tools.unique_by_index` | دالة |
| `أوديت_ويل_تولس_والك` | `auditwheel.tools.walk` | دالة |
| `أوديت_ويل_تولس_يس_سوبدير` | `auditwheel.tools.is_subdir` | دالة |
| `أوديت_ويل_تولس_ينفيرونمينت_افتراضي` | `auditwheel.tools.EnvironmentDefault` | دالة |
| `أوديت_ويل_جسون_دومبس` | `auditwheel.json.dumps` | دالة |
| `أوديت_ويل_جينيريكبكجكتكس_ين_جينيريك_بكج_كتكس` | `auditwheel.genericpkgctx.InGenericPkgCtx` | دالة |
| `أوديت_ويل_خطأ_اوديتوهيل_خطأ` | `auditwheel.error.AuditwheelError` | دالة |
| `أوديت_ويل_خطأ_نون_بلاتفورم_وهيل_خطأ` | `auditwheel.error.NonPlatformWheelError` | دالة |
| `أوديت_ويل_خطأ_وهيل_تولس_خطأ` | `auditwheel.error.WheelToolsError` | دالة |
| `أوديت_ويل_خطأ_ينفاليد_ليبك_خطأ` | `auditwheel.error.InvalidLibcError` | دالة |
| `أوديت_ويل_خيارات_الو_بور_بيثون_وهيل` | `auditwheel.options.allow_pure_python_wheel` | دالة |
| `أوديت_ويل_خيارات_ديسابل_يسا_تشيك` | `auditwheel.options.disable_isa_check` | دالة |
| `أوديت_ويل_خيارات_لدباثس` | `auditwheel.options.ldpaths` | دالة |
| `أوديت_ويل_ريبير_ألحق_رباث_ويثين_وهيل` | `auditwheel.repair.append_rpath_within_wheel` | دالة |
| `أوديت_ويل_ريبير_ريبير_وهيل` | `auditwheel.repair.repair_wheel` | دالة |
| `أوديت_ويل_ريبير_ستريب_سيمبولس` | `auditwheel.repair.strip_symbols` | دالة |
| `أوديت_ويل_ريبير_كوبيليب` | `auditwheel.repair.copylib` | دالة |
| `أوديت_ويل_سبومس_إنشاء_سبوم_فور_وهيل` | `auditwheel.sboms.create_sbom_for_wheel` | دالة |
| `أوديت_ويل_كونداتولس_ين_كوندا_بكج` | `auditwheel.condatools.InCondaPkg` | دالة |
| `أوديت_ويل_كونداتولس_ين_كوندا_بكج_كتكس` | `auditwheel.condatools.InCondaPkgCtx` | دالة |
| `أوديت_ويل_كونداتولس_ين_كوندا_بكج_كتكس_تكرار_فيليس` | `auditwheel.condatools.InCondaPkgCtx.iter_files` | دالة |
| `أوديت_ويل_لدتري_بارس_لد_باثس` | `auditwheel.lddtree.parse_ld_paths` | دالة |
| `أوديت_ويل_لدتري_بلاتفورم` | `auditwheel.lddtree.Platform` | دالة |
| `أوديت_ويل_لدتري_بلاتفورم_يس_كومباتيبل` | `auditwheel.lddtree.Platform.is_compatible` | دالة |
| `أوديت_ويل_لدتري_جد_ليب` | `auditwheel.lddtree.find_lib` | دالة |
| `أوديت_ويل_لدتري_ديدوب` | `auditwheel.lddtree.dedupe` | دالة |
| `أوديت_ويل_لدتري_ديناميك_ليبراري` | `auditwheel.lddtree.DynamicLibrary` | دالة |
| `أوديت_ويل_لدتري_ديناميك_يكسيكوتابل` | `auditwheel.lddtree.DynamicExecutable` | دالة |
| `أوديت_ويل_لدتري_ريدلينك` | `auditwheel.lddtree.readlink` | دالة |
| `أوديت_ويل_لدتري_لد` | `auditwheel.lddtree.ldd` | دالة |
| `أوديت_ويل_لدتري_لد_باثس_فروم_ارج` | `auditwheel.lddtree.ld_paths_from_arg` | دالة |
| `أوديت_ويل_لدتري_نورمباث` | `auditwheel.lddtree.normpath` | دالة |
| `أوديت_ويل_ليبك_ليبك` | `auditwheel.libc.Libc` | دالة |
| `أوديت_ويل_ليبك_ليبك_جلب_كورينت_فيرسيون` | `auditwheel.libc.Libc.get_current_version` | دالة |
| `أوديت_ويل_ليبك_ليبك_ديتيكت` | `auditwheel.libc.Libc.detect` | دالة |
| `أوديت_ويل_ليبك_ليبك_فيرسيون` | `auditwheel.libc.LibcVersion` | دالة |
| `أوديت_ويل_مين_ريبير_كونفيجور_بارسير` | `auditwheel.main_repair.configure_parser` | دالة |
| `أوديت_ويل_مين_ريبير_يكسيكوت` | `auditwheel.main_repair.execute` | دالة |
| `أوديت_ويل_مين_شو_برينتب` | `auditwheel.main_show.printp` | دالة |
| `أوديت_ويل_مين_شو_كونفيجور_بارسير` | `auditwheel.main_show.configure_parser` | دالة |
| `أوديت_ويل_مين_شو_يكسيكوت` | `auditwheel.main_show.execute` | دالة |
| `أوديت_ويل_مين_لدتري_كونفيجور_سوبارسير` | `auditwheel.main_lddtree.configure_subparser` | دالة |
| `أوديت_ويل_مين_لدتري_يكسيكوت` | `auditwheel.main_lddtree.execute` | دالة |
| `أوديت_ويل_مين_مين` | `auditwheel.main.main` | دالة |
| `أوديت_ويل_هاشفيل_هاشفيل` | `auditwheel.hashfile.hashfile` | دالة |
| `أوديت_ويل_وهيل_ابي_اناليز_وهيل_ابي` | `auditwheel.wheel_abi.analyze_wheel_abi` | دالة |
| `أوديت_ويل_وهيل_ابي_جلب_سيمبول_بوليسيس` | `auditwheel.wheel_abi.get_symbol_policies` | دالة |
| `أوديت_ويل_وهيل_ابي_جلب_فيرسيونيد_سيمبولس` | `auditwheel.wheel_abi.get_versioned_symbols` | دالة |
| `أوديت_ويل_وهيل_ابي_جلب_يكستيرنال_ليبس` | `auditwheel.wheel_abi.get_external_libs` | دالة |
| `أوديت_ويل_وهيل_ابي_حدّث` | `auditwheel.wheel_abi.update` | دالة |
| `أوديت_ويل_وهيل_ابي_وهيل_اب_I_معلومات` | `auditwheel.wheel_abi.WheelAbIInfo` | دالة |
| `أوديت_ويل_وهيل_ابي_وهيل_يلف_بيانات` | `auditwheel.wheel_abi.WheelElfData` | دالة |
| `أوديت_ويل_وهيلتولس_أضف_بلاتفورمس` | `auditwheel.wheeltools.add_platforms` | دالة |
| `أوديت_ويل_وهيلتولس_اندرويد_ابي_ليفيل` | `auditwheel.wheeltools.android_api_level` | دالة |
| `أوديت_ويل_وهيلتولس_جلب_وهيل_ارتشيتيكتور` | `auditwheel.wheeltools.get_wheel_architecture` | دالة |
| `أوديت_ويل_وهيلتولس_جلب_وهيل_بلاتفورمس` | `auditwheel.wheeltools.get_wheel_platforms` | دالة |
| `أوديت_ويل_وهيلتولس_جلب_وهيل_ليبك` | `auditwheel.wheeltools.get_wheel_libc` | دالة |
| `أوديت_ويل_وهيلتولس_ريوريت_ريكورد` | `auditwheel.wheeltools.rewrite_record` | دالة |
| `أوديت_ويل_وهيلتولس_ين_وهيل` | `auditwheel.wheeltools.InWheel` | دالة |
| `أوديت_ويل_وهيلتولس_ين_وهيل_كتكس` | `auditwheel.wheeltools.InWheelCtx` | دالة |
| `أوديت_ويل_وهيلتولس_ين_وهيل_كتكس_تكرار_فيليس` | `auditwheel.wheeltools.InWheelCtx.iter_files` | دالة |
| `أوديت_ويل_يلفوتيلس_جلب_ونديفينيد_سيمبولس` | `auditwheel.elfutils.get_undefined_symbols` | دالة |
| `أوديت_ويل_يلفوتيلس_صفّي_ونديفينيد_سيمبولس` | `auditwheel.elfutils.filter_undefined_symbols` | دالة |
| `أوديت_ويل_يلفوتيلس_يلف_اقرأ_دت_نيديد` | `auditwheel.elfutils.elf_read_dt_needed` | دالة |
| `أوديت_ويل_يلفوتيلس_يلف_جد_فيرسيونيد_سيمبولس` | `auditwheel.elfutils.elf_find_versioned_symbols` | دالة |
| `أوديت_ويل_يلفوتيلس_يلف_جد_وكس_2_سيمبولس` | `auditwheel.elfutils.elf_find_ucs2_symbols` | دالة |
| `أوديت_ويل_يلفوتيلس_يلف_ريفيرينسيس_بيفب_جبوف` | `auditwheel.elfutils.elf_references_pyfpe_jbuf` | دالة |
| `أوديت_ويل_يلفوتيلس_يلف_ملف_صفّي` | `auditwheel.elfutils.elf_file_filter` | دالة |
| `أوديت_ويل_يلفوتيلس_يلف_يس_بيثون_يكستينسيون` | `auditwheel.elfutils.elf_is_python_extension` | دالة |
| `أوديت_ويل_باتشير_TYPE_تشيكينج` | `auditwheel.patcher.TYPE_CHECKING` | ثابت |
| `أوديت_ويل_بوليسي_TYPE_تشيكينج` | `auditwheel.policy.TYPE_CHECKING` | ثابت |
| `أوديت_ويل_تمبديرس_TYPE_تشيكينج` | `auditwheel.tmpdirs.TYPE_CHECKING` | ثابت |
| `أوديت_ويل_تولس_TYPE_تشيكينج` | `auditwheel.tools.TYPE_CHECKING` | ثابت |
| `أوديت_ويل_جينيريكبكجكتكس_TYPE_تشيكينج` | `auditwheel.genericpkgctx.TYPE_CHECKING` | ثابت |
| `أوديت_ويل_خيارات_TYPE_تشيكينج` | `auditwheel.options.TYPE_CHECKING` | ثابت |
| `أوديت_ويل_ريبير_TYPE_تشيكينج` | `auditwheel.repair.TYPE_CHECKING` | ثابت |
| `أوديت_ويل_سبومس_TYPE_تشيكينج` | `auditwheel.sboms.TYPE_CHECKING` | ثابت |
| `أوديت_ويل_كونداتولس_TYPE_تشيكينج` | `auditwheel.condatools.TYPE_CHECKING` | ثابت |
| `أوديت_ويل_مين_شو_TYPE_تشيكينج` | `auditwheel.main_show.TYPE_CHECKING` | ثابت |
| `أوديت_ويل_مين_لدتري_TYPE_تشيكينج` | `auditwheel.main_lddtree.TYPE_CHECKING` | ثابت |
| `أوديت_ويل_وهيل_ابي_TYPE_تشيكينج` | `auditwheel.wheel_abi.TYPE_CHECKING` | ثابت |
| `أوديت_ويل_وهيلتولس_TYPE_تشيكينج` | `auditwheel.wheeltools.TYPE_CHECKING` | ثابت |
| `أوديت_ويل_يلفوتيلس_TYPE_تشيكينج` | `auditwheel.elfutils.TYPE_CHECKING` | ثابت |
