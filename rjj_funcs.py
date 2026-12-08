"""مولّد تلقائياً — مكتبة rjj لـ APL.

مكتبة rjj للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rjj، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RJJ_FUNCS = {
    "رج_PDF": "rjj.PDF",
    "رج_PDF_فوتير": "rjj.PDF.footer",
    "رج_PDF_هيدير": "rjj.PDF.header",
    "رج_أساس_64_كود_هاندلير": "rjj.base64codeHandler",
    "رج_إنشاء_بنج": "rjj.create_png",
    "رج_إنشاء_جيف": "rjj.create_gif",
    "رج_ابلي_يمبوت_نان": "rjj.apply_impute_nan",
    "رج_احذف_فيليس": "rjj.delete_files",
    "رج_اسيجن_عناصر_إلى_كومبونينتس": "rjj.assign_items_to_components",
    "رج_اقرأ_بيانات_ملف": "rjj.read_data_file",
    "رج_اوتبوت_اس_كسف_جسون": "rjj.output_as_csv_json",
    "رج_اوتيرج": "rjj.outerj",
    "رج_با_بت": "rjj.pa_pt",
    "رج_با_ر": "rjj.pa_r",
    "رج_با_را": "rjj.pa_ra",
    "رج_با_و": "rjj.pa_oa",
    "رج_با_يت": "rjj.pa_it",
    "رج_بارتيال_كوريلاتيونس": "rjj.partial_correlations",
    "رج_بلوتير": "rjj.plotter",
    "رج_بنج_2_يكو": "rjj.png2ico",
    "رج_بوكسبلوت": "rjj.boxplot",
    "رج_بوكسبلوتس": "rjj.boxplots",
    "رج_بي_مينيفير": "rjj.py_minifier",
    "رج_بي_مينيفير_2": "rjj.py_minifier2",
    "رج_بيانات_ملف_ريدير": "rjj.data_file_reader",
    "رج_بيتشارت": "rjj.piechart",
    "رج_بيرسون_ر": "rjj.pearson_r",
    "رج_بيريد_عينة_ت": "rjj.paired_sample_t",
    "رج_بيريد_عينة_ت_تيست": "rjj.paired_sample_t_test",
    "رج_بيريد_عينة_ت_تيست_ف_2": "rjj.paired_sample_t_test_v2",
    "رج_بيريد_عينة_تيست_بوير_اناليسيس": "rjj.paired_sample_ttest_power_analysis",
    "رج_بيندير": "rjj.binder",
    "رج_تشارتير": "rjj.charter",
    "رج_تيمب_كلينير_اب": "rjj.TempCleanerApp",
    "رج_تيمب_كلينير_اب_احذف_توب_ن": "rjj.TempCleanerApp.delete_top_n",
    "رج_تيمب_كلينير_اب_احذف_كل": "rjj.TempCleanerApp.delete_all",
    "رج_تيمب_كلينير_اب_احذف_ولد": "rjj.TempCleanerApp.delete_old",
    "رج_تيمب_كلينير_اب_ريفريش_بيانات": "rjj.TempCleanerApp.refresh_data",
    "رج_تيمب_كلينير_اب_ريفريش_سوماري": "rjj.TempCleanerApp.refresh_summary",
    "رج_تيمب_كلينير_اب_سيتوب_وي": "rjj.TempCleanerApp.setup_ui",
    "رج_تيميستامب_جلوي": "rjj.timestamp_glue",
    "رج_تيميستامب_كوتير": "rjj.timestamp_cutter",
    "رج_جافاسكريبت_مينيفي": "rjj.JavascriptMinify",
    "رج_جافاسكريبت_مينيفي_بلوك_كومينت": "rjj.JavascriptMinify.block_comment",
    "رج_جافاسكريبت_مينيفي_ريجيكس_ليتيرال": "rjj.JavascriptMinify.regex_literal",
    "رج_جافاسكريبت_مينيفي_سطر_كومينت": "rjj.JavascriptMinify.line_comment",
    "رج_جافاسكريبت_مينيفي_مينيفي": "rjj.JavascriptMinify.minify",
    "رج_جافاسكريبت_مينيفي_نيولين": "rjj.JavascriptMinify.newline",
    "رج_جسمينيفير": "rjj.jsminifier",
    "رج_جسون_ميرجير": "rjj.json_merger",
    "رج_جلب_أول_يدكس_فروم_قيم": "rjj.get_first_idxs_from_values",
    "رج_جلب_تيمب_فولدير": "rjj.get_temp_folder",
    "رج_جلب_ريجريسيون_فورمولا": "rjj.get_regression_formula",
    "رج_جلب_فري_باراميتير_يدكس": "rjj.get_free_parameter_idxs",
    "رج_جلب_فيليس_اند_هاشيس": "rjj.get_files_and_hashes",
    "رج_جلب_كولومن_معلومات": "rjj.get_column_info",
    "رج_جلب_متماثل_لوير_يدكس": "rjj.get_symmetric_lower_idxs",
    "رج_جلب_متماثل_وبير_يدكس": "rjj.get_symmetric_upper_idxs",
    "رج_جلب_ملف_معلومات": "rjj.get_file_info",
    "رج_جوينت": "rjj.joint",
    "رج_جوينتير": "rjj.jointer",
    "رج_جينيرات_بنج": "rjj.generate_png",
    "رج_جينيرات_تكست_ديسكريبتور": "rjj.generate_txt_descriptor",
    "رج_جينيرات_ريبورت": "rjj.generate_report",
    "رج_جينيرات_ريبورتس": "rjj.generate_reports",
    "رج_حمّل_اند_بروسيس_بيانات": "rjj.load_and_process_data",
    "رج_حمّل_ديسكريبتورس_فروم_جسون": "rjj.load_descriptors_from_json",
    "رج_دوبليكاتيون_ماتريكس": "rjj.duplication_matrix",
    "رج_دوبليكاتيون_ماتريكس_بر_بوست": "rjj.duplication_matrix_pre_post",
    "رج_ديتيكتور": "rjj.detector",
    "رج_ديسبلي_إحصاءات": "rjj.display_statistics",
    "رج_ديسبلي_جمّع": "rjj.display_group",
    "رج_ديسبلي_كولومن": "rjj.display_column",
    "رج_ديكود_أساس_64": "rjj.decode_base64",
    "رج_ر_بلوت_ريسولتس": "rjj.r_plot_results",
    "رج_روتاتور": "rjj.Rotator",
    "رج_روتاتور_فيت": "rjj.Rotator.fit",
    "رج_روتاتور_فيت_ترانسفورم": "rjj.Rotator.fit_transform",
    "رج_ريجريسيون": "rjj.regression",
    "رج_ريجريسيون_اناليسيس": "rjj.regression_analysis",
    "رج_ريجريسيون_بوير_اناليسيس": "rjj.regression_power_analysis",
    "رج_ريفيرسير": "rjj.reverser",
    "رج_ريليابيليتي_تيست": "rjj.reliability_test",
    "رج_ساف_ملف_ريبورت_إلى_كسف": "rjj.save_file_report_to_csv",
    "رج_ساف_ملف_معلومات_إلى_كسف": "rjj.save_file_info_to_csv",
    "رج_سبليتير": "rjj.spliter",
    "رج_سكاتير": "rjj.scatter",
    "رج_سكان_تيمب_فيليس": "rjj.scan_temp_files",
    "رج_سمك": "rjj.smc",
    "رج_سيليكت_جس_ملف": "rjj.select_js_file",
    "رج_سيليكت_ديسكريبتور_كومبونينت": "rjj.select_descriptor_component",
    "رج_سيليكت_كسف_ملف": "rjj.select_csv_file",
    "رج_سيليكت_كسف_ملف_جوي": "rjj.select_csv_file_gui",
    "رج_سيليكت_كولومن": "rjj.select_column",
    "رج_سيليكت_كولومن_فري": "rjj.select_column_free",
    "رج_سيليكت_كولومنس": "rjj.select_columns",
    "رج_سيليكت_كولومنكس": "rjj.select_columnx",
    "رج_شغّل_ريجريسيون": "rjj.run_regression",
    "رج_شغّل_كفا": "rjj.run_cfa",
    "رج_شغّل_يفا": "rjj.run_efa",
    "رج_شغّل_يفا_ثابت": "rjj.run_efa_fixed",
    "رج_شغّل_يكسبلوراتوري_عامل_اناليسيس": "rjj.run_exploratory_factor_analysis",
    "رج_صفّي": "rjj.filter",
    "رج_عدد_اند_بيرسينتاج": "rjj.count_and_percentage",
    "رج_فريد_يليمينتس": "rjj.unique_elements",
    "رج_فورمات_حجم": "rjj.format_size",
    "رج_فيت_اند_يفالوات": "rjj.fit_and_evaluate",
    "رج_فيل_لوير_دياج": "rjj.fill_lower_diag",
    "رج_قائمة_بنج_فيليس": "rjj.list_png_files",
    "رج_قائمة_بي_فيليس": "rjj.list_py_files",
    "رج_قائمة_بيانات_فيليس": "rjj.list_data_files",
    "رج_قائمة_بيثون_فيليس": "rjj.list_python_files",
    "رج_قائمة_جس_فيليس": "rjj.list_js_files",
    "رج_قائمة_جسون_فيليس": "rjj.list_json_files",
    "رج_قائمة_كسف_فيليس": "rjj.list_csv_files",
    "رج_قائمة_هتمل_فيليس": "rjj.list_html_files",
    "رج_قائمة_يكو_فيليس": "rjj.list_ico_files",
    "رج_ك_اناليزور": "rjj.cAnalyzor",
    "رج_ك_اناليزور_ترانسفورم": "rjj.cAnalyzor.transform",
    "رج_ك_اناليزور_جلب_ستاندارد_يرورس": "rjj.cAnalyzor.get_standard_errors",
    "رج_ك_اناليزور_جلب_موديل_يمبليد_كوف": "rjj.cAnalyzor.get_model_implied_cov",
    "رج_ك_اناليزور_فيت": "rjj.cAnalyzor.fit",
    "رج_كالكولات_إحصاءات": "rjj.calculate_statistics",
    "رج_كالكولات_بارتليت_سفيريسيتي": "rjj.calculate_bartlett_sphericity",
    "رج_كالكولات_كمو": "rjj.calculate_kmo",
    "رج_كالكولات_هاش": "rjj.calculate_hash",
    "رج_كرونباتش_الفا": "rjj.cronbach_alpha",
    "رج_كرونباتش_الفا_يف_ديليتيد": "rjj.cronbach_alpha_if_deleted",
    "رج_كسبليت": "rjj.xplit",
    "رج_كسجوينت": "rjj.xjoint",
    "رج_كسف_إلى_تكست": "rjj.csv_to_txt",
    "رج_كسف_إلى_جسون": "rjj.csv_to_json",
    "رج_كسماتش": "rjj.xmatch",
    "رج_كلوزتير": "rjj.cluzter",
    "رج_كلين_بيانات": "rjj.clean_data",
    "رج_كلين_تيمب": "rjj.clean_temp",
    "رج_كور": "rjj.corr",
    "رج_كوريلاتيون_اناليسيس": "rjj.correlation_analysis",
    "رج_كوريلاتيون_بوير_اناليسيس": "rjj.correlation_power_analysis",
    "رج_كوف": "rjj.cov",
    "رج_كوفاريانك_إلى_كوريلاتيون": "rjj.covariance_to_correlation",
    "رج_كومبوت_بوينت": "rjj.compute_point",
    "رج_كوموتاتيون_ماتريكس": "rjj.commutation_matrix",
    "رج_كونفيرتور": "rjj.convertor",
    "رج_كيلتير": "rjj.kilter",
    "رج_ليفين_ت": "rjj.levene_t",
    "رج_ليفين_تو": "rjj.levene_two",
    "رج_ليفين_تيست": "rjj.levene_test",
    "رج_ليفين_و": "rjj.levene_w",
    "رج_لينير": "rjj.liner",
    "رج_مابير": "rjj.mapper",
    "رج_ماتشير": "rjj.matcher",
    "رج_مك_دير": "rjj.mk_dir",
    "رج_موديل_بارسير": "rjj.ModelParser",
    "رج_موديل_بارسير_بارس_موديل_سبيسيفيكاتيون_فروم_اري": "rjj.ModelParser.parse_model_specification_from_array",
    "رج_موديل_بارسير_بارس_موديل_سبيسيفيكاتيون_فروم_قاموس": "rjj.ModelParser.parse_model_specification_from_dict",
    "رج_موديل_سبيسيفيكاتيون": "rjj.ModelSpecification",
    "رج_موديل_سبيسيفيكاتيون_انسخ": "rjj.ModelSpecification.copy",
    "رج_موديل_سبيسيفيكاتيون_جلب_موديل_سبيسيفيكاتيون_اس_قاموس": "rjj.ModelSpecification.get_model_specification_as_dict",
    "رج_ميرج_فاريانك_كوفاريانك": "rjj.merge_variance_covariance",
    "رج_مينيفي_بي": "rjj.minify_py",
    "رج_مينيفي_بي_2": "rjj.minify_py2",
    "رج_مينيفي_جس_ملف": "rjj.minify_js_file",
    "رج_مينيفي_جسون": "rjj.minify_json",
    "رج_مينيفي_جسون_ملف": "rjj.minify_json_file",
    "رج_مينيفي_هتمل": "rjj.minify_html",
    "رج_مينيفيجس": "rjj.minifyjs",
    "رج_هتمل_مينيفير": "rjj.html_minifier",
    "رج_هيتماب": "rjj.heatmap",
    "رج_واحد_عينة_ت": "rjj.one_sample_t",
    "رج_واحد_عينة_ت_تيست": "rjj.one_sample_t_test",
    "رج_واحد_عينة_ت_تيست_ف_2": "rjj.one_sample_t_test_v2",
    "رج_واحد_عينة_ز": "rjj.one_sample_z",
    "رج_واحد_عينة_ز_تيست": "rjj.one_sample_z_test",
    "رج_واحد_وي_انوفا": "rjj.one_way_anova",
    "رج_واحد_وي_انوفا_بوير_اناليسيس": "rjj.one_way_anova_power_analysis",
    "رج_واحد_وي_انوفا_ف_2": "rjj.one_way_anova_v2",
    "رج_واحد_وي_ف": "rjj.one_way_f",
    "رج_ونيكوير": "rjj.uniquer",
    "رج_ونيكويكس": "rjj.uniquex",
    "رج_ي_اناليزور": "rjj.eAnalyzor",
    "رج_ي_اناليزور_ترانسفورم": "rjj.eAnalyzor.transform",
    "رج_ي_اناليزور_جلب_عامل_فاريانك": "rjj.eAnalyzor.get_factor_variance",
    "رج_ي_اناليزور_جلب_كوموناليتيس": "rjj.eAnalyzor.get_communalities",
    "رج_ي_اناليزور_جلب_ونيكوينيسيس": "rjj.eAnalyzor.get_uniquenesses",
    "رج_ي_اناليزور_جلب_يجينفالويس": "rjj.eAnalyzor.get_eigenvalues",
    "رج_ي_اناليزور_سوفيسينسي": "rjj.eAnalyzor.sufficiency",
    "رج_ي_اناليزور_فيت": "rjj.eAnalyzor.fit",
    "رج_يراسير": "rjj.eraser",
    "رج_يكو_2_بنج": "rjj.ico2png",
    "رج_يمبوت_قيم": "rjj.impute_values",
    "رج_ينديبيند_عينة_ت": "rjj.independ_sample_t",
    "رج_ينديبيندينت_عينة_ت_تيست": "rjj.independent_sample_t_test",
    "رج_ينديبيندينت_عينة_ت_تيست_ف_2": "rjj.independent_sample_t_test_v2",
    "رج_ينديبيندينت_عينة_تيست_بوير_اناليسيس": "rjj.independent_sample_ttest_power_analysis",
    "رج_ينف_تشول": "rjj.inv_chol",
    "رج_ينكود_أساس_64": "rjj.encode_base64",
    "رج_ينيرج": "rjj.innerj",
}

RJJ_CONSTS = {
}

IMPORT_MODULES = ['rjj']
IMPORT_CHECK = r"(?<![\w.])(?:rjj)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RJJ_HELP = [
    "# rjj - مكتبة rjj للغة APL",
]

_RJJ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rjj_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RJJ_CONSTS:
        return RJJ_CONSTS[word]
    if word in RJJ_FUNCS:
        return RJJ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RJJ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RJJ_TOKEN.sub(_rjj_replace, text)
