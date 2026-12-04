"""مولّد تلقائياً — مكتبة pylatex لـ APL.

مكتبة pylatex للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylatex، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLATEX_FUNCS = {
    "بيلاتيكس_أساس_كلاسيس_عشري_عشري": "pylatex.base_classes.float.Float",
    "بيلاتيكس_أساس_كلاسيس_عشري_عشري_أضف_كابتيون": "pylatex.base_classes.float.Float.add_caption",
    "بيلاتيكس_أساس_كلاسيس_كوماند_ارجومينتس": "pylatex.base_classes.command.Arguments",
    "بيلاتيكس_أساس_كلاسيس_كوماند_ارجومينتس_دومبس": "pylatex.base_classes.command.Arguments.dumps",
    "بيلاتيكس_أساس_كلاسيس_كوماند_باراميتيرس": "pylatex.base_classes.command.Parameters",
    "بيلاتيكس_أساس_كلاسيس_كوماند_خيارات": "pylatex.base_classes.command.Options",
    "بيلاتيكس_أساس_كلاسيس_كوماند_خيارات_دومبس": "pylatex.base_classes.command.Options.dumps",
    "بيلاتيكس_أساس_كلاسيس_كوماند_سبيسيال_ارجومينتس": "pylatex.base_classes.command.SpecialArguments",
    "بيلاتيكس_أساس_كلاسيس_كوماند_سبيسيال_ارجومينتس_دومبس": "pylatex.base_classes.command.SpecialArguments.dumps",
    "بيلاتيكس_أساس_كلاسيس_كوماند_سبيسيال_خيارات": "pylatex.base_classes.command.SpecialOptions",
    "بيلاتيكس_أساس_كلاسيس_كوماند_سبيسيال_خيارات_دومبس": "pylatex.base_classes.command.SpecialOptions.dumps",
    "بيلاتيكس_أساس_كلاسيس_كوماند_كوماند": "pylatex.base_classes.command.Command",
    "بيلاتيكس_أساس_كلاسيس_كوماند_كوماند_أساس": "pylatex.base_classes.command.CommandBase",
    "بيلاتيكس_أساس_كلاسيس_كوماند_كوماند_أساس_دومبس": "pylatex.base_classes.command.CommandBase.dumps",
    "بيلاتيكس_أساس_كلاسيس_كوماند_ونساف_كوماند": "pylatex.base_classes.command.UnsafeCommand",
    "بيلاتيكس_أساس_كلاسيس_كونتينيرس_فراجمينت": "pylatex.base_classes.containers.Fragment",
    "بيلاتيكس_أساس_كلاسيس_كونتينيرس_فراجمينت_دومبس": "pylatex.base_classes.containers.Fragment.dumps",
    "بيلاتيكس_أساس_كلاسيس_كونتينيرس_كونتينير": "pylatex.base_classes.containers.Container",
    "بيلاتيكس_أساس_كلاسيس_كونتينيرس_كونتينير_إنشاء": "pylatex.base_classes.containers.Container.create",
    "بيلاتيكس_أساس_كلاسيس_كونتينيرس_كونتينير_دومبس_باكاجيس": "pylatex.base_classes.containers.Container.dumps_packages",
    "بيلاتيكس_أساس_كلاسيس_كونتينيرس_كونتينير_دومبس_كونتينت": "pylatex.base_classes.containers.Container.dumps_content",
    "بيلاتيكس_أساس_كلاسيس_كونتينيرس_كونتينير_كوماند": "pylatex.base_classes.containers.ContainerCommand",
    "بيلاتيكس_أساس_كلاسيس_كونتينيرس_كونتينير_كوماند_دومبس": "pylatex.base_classes.containers.ContainerCommand.dumps",
    "بيلاتيكس_أساس_كلاسيس_كونتينيرس_ينفيرونمينت": "pylatex.base_classes.containers.Environment",
    "بيلاتيكس_أساس_كلاسيس_كونتينيرس_ينفيرونمينت_دومبس": "pylatex.base_classes.containers.Environment.dumps",
    "بيلاتيكس_أساس_كلاسيس_لاتيكس_وبجيكت_لاتيكس_وبجيكت": "pylatex.base_classes.latex_object.LatexObject",
    "بيلاتيكس_أساس_كلاسيس_لاتيكس_وبجيكت_لاتيكس_وبجيكت_جينيرات_تيكس": "pylatex.base_classes.latex_object.LatexObject.generate_tex",
    "بيلاتيكس_أساس_كلاسيس_لاتيكس_وبجيكت_لاتيكس_وبجيكت_دومبس": "pylatex.base_classes.latex_object.LatexObject.dumps",
    "بيلاتيكس_أساس_كلاسيس_لاتيكس_وبجيكت_لاتيكس_وبجيكت_دومبس_اس_كونتينت": "pylatex.base_classes.latex_object.LatexObject.dumps_as_content",
    "بيلاتيكس_أساس_كلاسيس_لاتيكس_وبجيكت_لاتيكس_وبجيكت_دومبس_باكاجيس": "pylatex.base_classes.latex_object.LatexObject.dumps_packages",
    "بيلاتيكس_أساس_كلاسيس_لاتيكس_وبجيكت_لاتيكس_وبجيكت_فرّغ": "pylatex.base_classes.latex_object.LatexObject.dump",
    "بيلاتيكس_أساس_كلاسيس_لاتيكس_وبجيكت_لاتيكس_وبجيكت_فرّغ_باكاجيس": "pylatex.base_classes.latex_object.LatexObject.dump_packages",
    "بيلاتيكس_إعداد_فيرسيون_1": "pylatex.config.Version1",
    "بيلاتيكس_إعداد_فيرسيون_1_تشانج": "pylatex.config.Version1.change",
    "بيلاتيكس_إعداد_فيرسيون_1_وس": "pylatex.config.Version1.use",
    "بيلاتيكس_إعداد_فيرسيون_2": "pylatex.config.Version2",
    "بيلاتيكس_باسيك_H_فيل": "pylatex.basic.HFill",
    "بيلاتيكس_باسيك_جديد_باج": "pylatex.basic.NewPage",
    "بيلاتيكس_باسيك_جديد_سطر": "pylatex.basic.NewLine",
    "بيلاتيكس_باسيك_سطر_بريك": "pylatex.basic.LineBreak",
    "بيلاتيكس_باسيك_سمال_نص": "pylatex.basic.SmallText",
    "بيلاتيكس_باسيك_فوتنوت_نص": "pylatex.basic.FootnoteText",
    "بيلاتيكس_باسيك_لارج_نص": "pylatex.basic.LargeText",
    "بيلاتيكس_باسيك_ميديوم_نص": "pylatex.basic.MediumText",
    "بيلاتيكس_باسيك_نص_كولور": "pylatex.basic.TextColor",
    "بيلاتيكس_باسيك_هوج_نص": "pylatex.basic.HugeText",
    "بيلاتيكس_باكاج_باكاج": "pylatex.package.Package",
    "بيلاتيكس_بوسيتيون_سينتير": "pylatex.position.Center",
    "بيلاتيكس_بوسيتيون_فلوش_يسار": "pylatex.position.FlushLeft",
    "بيلاتيكس_بوسيتيون_فلوش_يمين": "pylatex.position.FlushRight",
    "بيلاتيكس_بوسيتيون_فيرتيكال_سباك": "pylatex.position.VerticalSpace",
    "بيلاتيكس_بوسيتيون_ميني_باج": "pylatex.position.MiniPage",
    "بيلاتيكس_بوسيتيون_نص_بلوك": "pylatex.position.TextBlock",
    "بيلاتيكس_بوسيتيون_هوريزونتال_سباك": "pylatex.position.HorizontalSpace",
    "بيلاتيكس_تابل_تابل": "pylatex.table.Table",
    "بيلاتيكس_تابل_تابو": "pylatex.table.Tabu",
    "بيلاتيكس_تابل_تابو_دومبس": "pylatex.table.Tabu.dumps",
    "بيلاتيكس_تابل_تابولار": "pylatex.table.Tabular",
    "بيلاتيكس_تابل_تابولار_أضف_رو": "pylatex.table.Tabular.add_row",
    "بيلاتيكس_تابل_تابولار_أضف_هلين": "pylatex.table.Tabular.add_hline",
    "بيلاتيكس_تابل_تابولار_أضف_يمبتي_رو": "pylatex.table.Tabular.add_empty_row",
    "بيلاتيكس_تابل_تابولار_دومبس": "pylatex.table.Tabular.dumps",
    "بيلاتيكس_تابل_تابولار_دومبس_كونتينت": "pylatex.table.Tabular.dumps_content",
    "بيلاتيكس_تابل_تابولاركس": "pylatex.table.Tabularx",
    "بيلاتيكس_تابل_كولومن_نوع": "pylatex.table.ColumnType",
    "بيلاتيكس_تابل_لونج_تابل": "pylatex.table.LongTable",
    "بيلاتيكس_تابل_لونج_تابل_نهاية_تابل_آخر_فوتير": "pylatex.table.LongTable.end_table_last_footer",
    "بيلاتيكس_تابل_لونج_تابل_نهاية_تابل_فوتير": "pylatex.table.LongTable.end_table_footer",
    "بيلاتيكس_تابل_لونج_تابل_نهاية_تابل_هيدير": "pylatex.table.LongTable.end_table_header",
    "بيلاتيكس_تابل_لونج_تابو": "pylatex.table.LongTabu",
    "بيلاتيكس_تابل_لونج_تابولاركس": "pylatex.table.LongTabularx",
    "بيلاتيكس_تابل_مولتي_رو": "pylatex.table.MultiRow",
    "بيلاتيكس_تابل_مولتي_رو_دومبس": "pylatex.table.MultiRow.dumps",
    "بيلاتيكس_تابل_مولتي_كولومن": "pylatex.table.MultiColumn",
    "بيلاتيكس_تابل_مولتي_كولومن_دومبس": "pylatex.table.MultiColumn.dumps",
    "بيلاتيكس_تيكز_اكسيس": "pylatex.tikz.Axis",
    "بيلاتيكس_تيكز_بلوت": "pylatex.tikz.Plot",
    "بيلاتيكس_تيكز_بلوت_دومبس": "pylatex.tikz.Plot.dumps",
    "بيلاتيكس_تيكز_تيك_Z": "pylatex.tikz.TikZ",
    "بيلاتيكس_تيكز_تيك_Z_خيارات": "pylatex.tikz.TikZOptions",
    "بيلاتيكس_تيكز_تيك_Z_خيارات_ألحق_بوسيتيونال": "pylatex.tikz.TikZOptions.append_positional",
    "بيلاتيكس_تيكز_تيك_Z_دراو": "pylatex.tikz.TikZDraw",
    "بيلاتيكس_تيكز_تيك_Z_سكوب": "pylatex.tikz.TikZScope",
    "بيلاتيكس_تيكز_تيك_Z_كوردينات": "pylatex.tikz.TikZCoordinate",
    "بيلاتيكس_تيكز_تيك_Z_كوردينات_دومبس": "pylatex.tikz.TikZCoordinate.dumps",
    "بيلاتيكس_تيكز_تيك_Z_كوردينات_ديستانك_إلى": "pylatex.tikz.TikZCoordinate.distance_to",
    "بيلاتيكس_تيكز_تيك_Z_كوردينات_فروم_نص": "pylatex.tikz.TikZCoordinate.from_str",
    "بيلاتيكس_تيكز_تيك_Z_مسار": "pylatex.tikz.TikZPath",
    "بيلاتيكس_تيكز_تيك_Z_مسار_ألحق": "pylatex.tikz.TikZPath.append",
    "بيلاتيكس_تيكز_تيك_Z_مسار_دومبس": "pylatex.tikz.TikZPath.dumps",
    "بيلاتيكس_تيكز_تيك_Z_مسار_قائمة": "pylatex.tikz.TikZPathList",
    "بيلاتيكس_تيكز_تيك_Z_مسار_قائمة_ألحق": "pylatex.tikz.TikZPathList.append",
    "بيلاتيكس_تيكز_تيك_Z_مسار_قائمة_دومبس": "pylatex.tikz.TikZPathList.dumps",
    "بيلاتيكس_تيكز_تيك_Z_نود": "pylatex.tikz.TikZNode",
    "بيلاتيكس_تيكز_تيك_Z_نود_انتشور": "pylatex.tikz.TikZNodeAnchor",
    "بيلاتيكس_تيكز_تيك_Z_نود_انتشور_دومبس": "pylatex.tikz.TikZNodeAnchor.dumps",
    "بيلاتيكس_تيكز_تيك_Z_نود_جلب_انتشور_بوينت": "pylatex.tikz.TikZNode.get_anchor_point",
    "بيلاتيكس_تيكز_تيك_Z_نود_دومبس": "pylatex.tikz.TikZNode.dumps",
    "بيلاتيكس_تيكز_تيك_Z_وبجيكت": "pylatex.tikz.TikZObject",
    "بيلاتيكس_تيكز_تيك_Z_وسير_مسار": "pylatex.tikz.TikZUserPath",
    "بيلاتيكس_تيكز_تيك_Z_وسير_مسار_دومبس": "pylatex.tikz.TikZUserPath.dumps",
    "بيلاتيكس_دوكومينت_دوكومينت": "pylatex.document.Document",
    "بيلاتيكس_دوكومينت_دوكومينت_أضف_كولور": "pylatex.document.Document.add_color",
    "بيلاتيكس_دوكومينت_دوكومينت_تشانج_باج_ستيل": "pylatex.document.Document.change_page_style",
    "بيلاتيكس_دوكومينت_دوكومينت_تشانج_دوكومينت_ستيل": "pylatex.document.Document.change_document_style",
    "بيلاتيكس_دوكومينت_دوكومينت_تشانج_طول": "pylatex.document.Document.change_length",
    "بيلاتيكس_دوكومينت_دوكومينت_جينيرات_بدف": "pylatex.document.Document.generate_pdf",
    "بيلاتيكس_دوكومينت_دوكومينت_جينيرات_تيكس": "pylatex.document.Document.generate_tex",
    "بيلاتيكس_دوكومينت_دوكومينت_دومبس": "pylatex.document.Document.dumps",
    "بيلاتيكس_دوكومينت_دوكومينت_ضبط_فاريابل": "pylatex.document.Document.set_variable",
    "بيلاتيكس_سيكتيون_باراجراف": "pylatex.section.Paragraph",
    "بيلاتيكس_سيكتيون_تشابتير": "pylatex.section.Chapter",
    "بيلاتيكس_سيكتيون_جزء": "pylatex.section.Part",
    "بيلاتيكس_سيكتيون_سوباراجراف": "pylatex.section.Subparagraph",
    "بيلاتيكس_سيكتيون_سوبسوبسيكتيون": "pylatex.section.Subsubsection",
    "بيلاتيكس_سيكتيون_سوبسيكتيون": "pylatex.section.Subsection",
    "بيلاتيكس_سيكتيون_سيكتيون": "pylatex.section.Section",
    "بيلاتيكس_سيكتيون_سيكتيون_دومبس": "pylatex.section.Section.dumps",
    "بيلاتيكس_فراميس_F_بوكس": "pylatex.frames.FBox",
    "بيلاتيكس_فراميس_مد_فراميد": "pylatex.frames.MdFramed",
    "بيلاتيكس_فيجور_ستاند_الون_جرافيك": "pylatex.figure.StandAloneGraphic",
    "بيلاتيكس_فيجور_سوب_فيجور": "pylatex.figure.SubFigure",
    "بيلاتيكس_فيجور_سوب_فيجور_أضف_يماج": "pylatex.figure.SubFigure.add_image",
    "بيلاتيكس_فيجور_فيجور": "pylatex.figure.Figure",
    "بيلاتيكس_فيجور_فيجور_أضف_بلوت": "pylatex.figure.Figure.add_plot",
    "بيلاتيكس_فيجور_فيجور_أضف_يماج": "pylatex.figure.Figure.add_image",
    "بيلاتيكس_كوانتيتيس_كوانتيتي": "pylatex.quantities.Quantity",
    "بيلاتيكس_لابيلريف_اوتوريف": "pylatex.labelref.Autoref",
    "بيلاتيكس_لابيلريف_باجيريف": "pylatex.labelref.Pageref",
    "بيلاتيكس_لابيلريف_ريف": "pylatex.labelref.Ref",
    "بيلاتيكس_لابيلريف_ريف_لابيل_أساس": "pylatex.labelref.RefLabelBase",
    "بيلاتيكس_لابيلريف_كريف": "pylatex.labelref.Cref",
    "بيلاتيكس_لابيلريف_كريف_وب": "pylatex.labelref.CrefUp",
    "بيلاتيكس_لابيلريف_لابيل": "pylatex.labelref.Label",
    "بيلاتيكس_لابيلريف_ماركير": "pylatex.labelref.Marker",
    "بيلاتيكس_لابيلريف_ماركير_دومبس": "pylatex.labelref.Marker.dumps",
    "بيلاتيكس_لابيلريف_هيبيريف": "pylatex.labelref.Hyperref",
    "بيلاتيكس_لابيلريف_يقريف": "pylatex.labelref.Eqref",
    "بيلاتيكس_ليستس_ديسكريبتيون": "pylatex.lists.Description",
    "بيلاتيكس_ليستس_ديسكريبتيون_أضف_عنصر": "pylatex.lists.Description.add_item",
    "بيلاتيكس_ليستس_قائمة": "pylatex.lists.List",
    "بيلاتيكس_ليستس_قائمة_أضف_عنصر": "pylatex.lists.List.add_item",
    "بيلاتيكس_ليستس_يتيميز": "pylatex.lists.Itemize",
    "بيلاتيكس_ليستس_ينوميرات": "pylatex.lists.Enumerate",
    "بيلاتيكس_ماث_اليجنات": "pylatex.math.Alignat",
    "بيلاتيكس_ماث_فيكتور_اسم": "pylatex.math.VectorName",
    "بيلاتيكس_ماث_ماتريكس": "pylatex.math.Matrix",
    "بيلاتيكس_ماث_ماتريكس_دومبس_كونتينت": "pylatex.math.Matrix.dumps_content",
    "بيلاتيكس_ماث_ماث": "pylatex.math.Math",
    "بيلاتيكس_ماث_ماث_دومبس": "pylatex.math.Math.dumps",
    "بيلاتيكس_هيدفوت_باج_ستيل": "pylatex.headfoot.PageStyle",
    "بيلاتيكس_هيدفوت_باج_ستيل_تشانج_ثيكنيس": "pylatex.headfoot.PageStyle.change_thickness",
    "بيلاتيكس_هيدفوت_رأس": "pylatex.headfoot.Head",
    "بيلاتيكس_هيدفوت_سيمبل_باج_رقم": "pylatex.headfoot.simple_page_number",
    "بيلاتيكس_هيدفوت_فوت": "pylatex.headfoot.Foot",
    "بيلاتيكس_وتيلس_بولد": "pylatex.utils.bold",
    "بيلاتيكس_وتيلس_دومبس_قائمة": "pylatex.utils.dumps_list",
    "بيلاتيكس_وتيلس_رم_تيمب_دير": "pylatex.utils.rm_temp_dir",
    "بيلاتيكس_وتيلس_فيرباتيم": "pylatex.utils.verbatim",
    "بيلاتيكس_وتيلس_فيكس_فيلينام": "pylatex.utils.fix_filename",
    "بيلاتيكس_وتيلس_ماك_تيمب_دير": "pylatex.utils.make_temp_dir",
    "بيلاتيكس_وتيلس_نو_يسكاب": "pylatex.utils.NoEscape",
    "بيلاتيكس_وتيلس_يتاليك": "pylatex.utils.italic",
    "بيلاتيكس_وتيلس_يسكاب_لاتيكس": "pylatex.utils.escape_latex",
    "بيلاتيكس_يرورس_بي_لا_تي_X_خطأ": "pylatex.errors.PyLaTeXError",
    "بيلاتيكس_يرورس_تابل_خطأ": "pylatex.errors.TableError",
    "بيلاتيكس_يرورس_تابل_رو_حجم_خطأ": "pylatex.errors.TableRowSizeError",
    "بيلاتيكس_يرورس_كومبيلير_خطأ": "pylatex.errors.CompilerError",
}

PYLATEX_CONSTS = {
}

IMPORT_MODULES = ['pylatex', 'pylatex.base_classes.command', 'pylatex.base_classes.containers', 'pylatex.base_classes.float', 'pylatex.base_classes.latex_object', 'pylatex.basic', 'pylatex.config', 'pylatex.document', 'pylatex.errors', 'pylatex.figure', 'pylatex.frames', 'pylatex.headfoot', 'pylatex.labelref', 'pylatex.lists', 'pylatex.math', 'pylatex.package', 'pylatex.position', 'pylatex.quantities', 'pylatex.section', 'pylatex.table', 'pylatex.tikz', 'pylatex.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pylatex)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLATEX_HELP = [
    "# pylatex - مكتبة pylatex للغة APL",
]

_PYLATEX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylatex_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLATEX_CONSTS:
        return PYLATEX_CONSTS[word]
    if word in PYLATEX_FUNCS:
        return PYLATEX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLATEX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLATEX_TOKEN.sub(_pylatex_replace, text)
