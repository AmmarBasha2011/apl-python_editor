"""مولّد تلقائياً — مكتبة python_editor لـ APL.

مكتبة python_editor — مكتبة editor للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية editor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_EDITOR_FUNCS = {
    "يديتور_ويدجيتس_EPICS_بلاسيهولدير": "editor.widgets.EPICSPlaceholder",
    "يديتور_ويدجيتس_افتراضي_يكون": "editor.widgets.default_icon",
    "يديتور_ويدجيتس_تولبوكس_ستشيدولينج_تيمير_ويدجيت": "editor.widgets.toolbox_scheduling.TimerWidget",
    "يديتور_ويدجيتس_تولبوكس_ستشيدولينج_تيمير_ويدجيت_إيقاف": "editor.widgets.toolbox_scheduling.TimerWidget.stop",
    "يديتور_ويدجيتس_تولبوكس_ستشيدولينج_تيمير_ويدجيت_بدء": "editor.widgets.toolbox_scheduling.TimerWidget.start",
    "يديتور_ويدجيتس_تولبوكس_ستشيدولينج_تيمير_ويدجيت_ونيلابسيد": "editor.widgets.toolbox_scheduling.TimerWidget.onelapsed",
    "يديتور_ويدجيتس_سيمينس_بلاسيهولدير": "editor.widgets.SIEMENSPlaceholder",
    "يديتور_ويدجيتس_وبينكف_بلاسيهولدير": "editor.widgets.OPENCVPlaceholder",
    "يديتور_يديتور_بروجيكت": "editor.editor.Project",
    "يديتور_يديتور_بروجيكت_بريبار_مسار_إلى_ثيس_ويدجيت": "editor.editor.Project.prepare_path_to_this_widget",
    "يديتور_يديتور_بروجيكت_تشيك_بيندينج_ليستينيرس": "editor.editor.Project.check_pending_listeners",
    "يديتور_يديتور_بروجيكت_حمّل": "editor.editor.Project.load",
    "يديتور_يديتور_بروجيكت_ريبر_ويدجيت_فور_يديتور": "editor.editor.Project.repr_widget_for_editor",
    "يديتور_يديتور_بروجيكت_ساف": "editor.editor.Project.save",
    "يديتور_يديتور_بروجيكت_شاولد_حدّث": "editor.editor.Project.shouldUpdate",
    "يديتور_يديتور_بروجيكت_يكسبورت_ويدجيت_فور_اب_تيمبلات": "editor.editor.Project.export_widget_for_app_template",
    "يديتور_يديتور_حمّل_ساورك": "editor.editor.load_source",
    "يديتور_يديتور_دراج_هيلبير": "editor.editor.DragHelper",
    "يديتور_يديتور_دراج_هيلبير_حدّث_بوسيتيون": "editor.editor.DragHelper.update_position",
    "يديتور_يديتور_دراج_هيلبير_سيتوب": "editor.editor.DragHelper.setup",
    "يديتور_يديتور_دراج_هيلبير_عند_دراج": "editor.editor.DragHelper.on_drag",
    "يديتور_يديتور_دراجابل_عنصر": "editor.editor.DraggableItem",
    "يديتور_يديتور_دراجابل_عنصر_إيقاف_دراج": "editor.editor.DraggableItem.stop_drag",
    "يديتور_يديتور_دراجابل_عنصر_بدء_دراج": "editor.editor.DraggableItem.start_drag",
    "يديتور_يديتور_دراجابل_عنصر_حدّث_بوسيتيون": "editor.editor.DraggableItem.update_position",
    "يديتور_يديتور_دراجابل_عنصر_راوند_جريد": "editor.editor.DraggableItem.round_grid",
    "يديتور_يديتور_دراجابل_عنصر_سيتوب": "editor.editor.DraggableItem.setup",
    "يديتور_يديتور_دراجابل_عنصر_ضبط_سناب_جريد_حجم": "editor.editor.DraggableItem.set_snap_grid_size",
    "يديتور_يديتور_دراجابل_عنصر_عند_دراج": "editor.editor.DraggableItem.on_drag",
    "يديتور_يديتور_ريسيز_هيلبير": "editor.editor.ResizeHelper",
    "يديتور_يديتور_ريسيز_هيلبير_حدّث_بوسيتيون": "editor.editor.ResizeHelper.update_position",
    "يديتور_يديتور_ريسيز_هيلبير_سيتوب": "editor.editor.ResizeHelper.setup",
    "يديتور_يديتور_ريسيز_هيلبير_عند_دراج": "editor.editor.ResizeHelper.on_drag",
    "يديتور_يديتور_سفج_دراجابل_بوينت": "editor.editor.SvgDraggablePoint",
    "يديتور_يديتور_سفج_دراجابل_بوينت_حدّث_بوسيتيون": "editor.editor.SvgDraggablePoint.update_position",
    "يديتور_يديتور_سفج_دراجابل_بوينت_سيتوب": "editor.editor.SvgDraggablePoint.setup",
    "يديتور_يديتور_سفج_دراجابل_بوينت_عند_دراج": "editor.editor.SvgDraggablePoint.on_drag",
    "يديتور_يديتور_سفج_دراجابل_ريكتانجل_ريسيز_بوينت": "editor.editor.SvgDraggableRectangleResizePoint",
    "يديتور_يديتور_سفج_دراجابل_ريكتانجل_ريسيز_بوينت_حدّث_بوسيتيون": "editor.editor.SvgDraggableRectangleResizePoint.update_position",
    "يديتور_يديتور_سفج_دراجابل_ريكتانجل_ريسيز_بوينت_سيتوب": "editor.editor.SvgDraggableRectangleResizePoint.setup",
    "يديتور_يديتور_سفج_دراجابل_ريكتانجل_ريسيز_بوينت_عند_دراج": "editor.editor.SvgDraggableRectangleResizePoint.on_drag",
    "يديتور_يديتور_سفج_دراجابل_سيركل_ريسيز_راديوس": "editor.editor.SvgDraggableCircleResizeRadius",
    "يديتور_يديتور_سفج_دراجابل_سيركل_ريسيز_راديوس_حدّث_بوسيتيون": "editor.editor.SvgDraggableCircleResizeRadius.update_position",
    "يديتور_يديتور_سفج_دراجابل_سيركل_ريسيز_راديوس_سيتوب": "editor.editor.SvgDraggableCircleResizeRadius.setup",
    "يديتور_يديتور_سفج_دراجابل_سيركل_ريسيز_راديوس_عند_دراج": "editor.editor.SvgDraggableCircleResizeRadius.on_drag",
    "يديتور_يديتور_عند_دروبيد": "editor.editor.on_dropped",
    "يديتور_يديتور_ويدجيتس_افتراضي_يكون": "editor.editor_widgets.default_icon",
    "يديتور_يديتور_ويدجيتس_انسخ_فونك": "editor.editor_widgets.copy_func",
    "يديتور_يديتور_ويدجيتس_بروجيكت_كونفيجوراتيون_ديالوج": "editor.editor_widgets.ProjectConfigurationDialog",
    "يديتور_يديتور_ويدجيتس_بروجيكت_كونفيجوراتيون_ديالوج_شو": "editor.editor_widgets.ProjectConfigurationDialog.show",
    "يديتور_يديتور_ويدجيتس_بروجيكت_كونفيجوراتيون_ديالوج_فروم_فيلدس_إلى_قاموس": "editor.editor_widgets.ProjectConfigurationDialog.from_fields_to_dict",
    "يديتور_يديتور_ويدجيتس_بروجيكت_كونفيجوراتيون_ديالوج_فروم_قاموس_إلى_فيلدس": "editor.editor_widgets.ProjectConfigurationDialog.from_dict_to_fields",
    "يديتور_يديتور_ويدجيتس_بروجيكت_كونفيجوراتيون_ديالوج_كونفيرم_ديالوج": "editor.editor_widgets.ProjectConfigurationDialog.confirm_dialog",
    "يديتور_يديتور_ويدجيتس_تول_بار": "editor.editor_widgets.ToolBar",
    "يديتور_يديتور_ويدجيتس_تول_بار_أضف_كوماند": "editor.editor_widgets.ToolBar.add_command",
    "يديتور_يديتور_ويدجيتس_سيجنال_كونيكتيون": "editor.editor_widgets.SignalConnection",
    "يديتور_يديتور_ويدجيتس_سيجنال_كونيكتيون_ديسكونيكت": "editor.editor_widgets.SignalConnection.disconnect",
    "يديتور_يديتور_ويدجيتس_سيجنال_كونيكتيون_عند_كونيكتيون": "editor.editor_widgets.SignalConnection.on_connection",
    "يديتور_يديتور_ويدجيتس_سيجنال_كونيكتيون_عند_ليستينير_سيليكتيون": "editor.editor_widgets.SignalConnection.on_listener_selection",
    "يديتور_يديتور_ويدجيتس_سيجنال_كونيكتيون_ماناجير": "editor.editor_widgets.SignalConnectionManager",
    "يديتور_يديتور_ويدجيتس_سيجنال_كونيكتيون_ماناجير_بويلد_ويدجيت_قائمة_فروم_تري": "editor.editor_widgets.SignalConnectionManager.build_widget_list_from_tree",
    "يديتور_يديتور_ويدجيتس_سيجنال_كونيكتيون_ماناجير_حدّث": "editor.editor_widgets.SignalConnectionManager.update",
    "يديتور_يديتور_ويدجيتس_فاك_ليستينير_فونك": "editor.editor_widgets.fakeListenerFunc",
    "يديتور_يديتور_ويدجيتس_كلاس_يفينت_كونيكتور_يديتور": "editor.editor_widgets.ClassEventConnectorEditor",
    "يديتور_يديتور_ويدجيتس_ويدجيت_كوليكتيون": "editor.editor_widgets.WidgetCollection",
    "يديتور_يديتور_ويدجيتس_ويدجيت_كوليكتيون_أضف_ويدجيت_إلى_كوليكتيون": "editor.editor_widgets.WidgetCollection.add_widget_to_collection",
    "يديتور_يديتور_ويدجيتس_ويدجيت_كوليكتيون_حمّل_اديتيونال_ويدجيتس": "editor.editor_widgets.WidgetCollection.load_additional_widgets",
    "يديتور_يديتور_ويدجيتس_ويدجيت_هيلبير": "editor.editor_widgets.WidgetHelper",
    "يديتور_يديتور_ويدجيتس_ويدجيت_هيلبير_إنشاء_ينستانك": "editor.editor_widgets.WidgetHelper.create_instance",
    "يديتور_يديتور_ويدجيتس_ويدجيت_هيلبير_بويلد_ويدجيت_اسم_قائمة_فروم_تري": "editor.editor_widgets.WidgetHelper.build_widget_name_list_from_tree",
    "يديتور_يديتور_ويدجيتس_ويدجيت_هيلبير_بويلد_ويدجيت_وسيد_مفاتيح_قائمة_فروم_تري": "editor.editor_widgets.WidgetHelper.build_widget_used_keys_list_from_tree",
    "يديتور_يديتور_ويدجيتس_ويدجيت_هيلبير_عند_دروبيد": "editor.editor_widgets.WidgetHelper.on_dropped",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_أساس": "editor.editor_widgets.EditorAttributeInputBase",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_أساس_64_يماج": "editor.editor_widgets.EditorAttributeInputBase64Image",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_أساس_64_يماج_ملف_ديالوج_كونفيرميد": "editor.editor_widgets.EditorAttributeInputBase64Image.file_dialog_confirmed",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_أساس_ضبط_فاليد": "editor.editor_widgets.EditorAttributeInputBase.set_valid",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_أساس_ضبط_قيمة": "editor.editor_widgets.EditorAttributeInputBase.set_value",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_أساس_عند_اتريبوت_احذف": "editor.editor_widgets.EditorAttributeInputBase.on_attribute_remove",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_أساس_عند_اتريبوت_تشانجيد": "editor.editor_widgets.EditorAttributeInputBase.on_attribute_changed",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_جينيريك": "editor.editor_widgets.EditorAttributeInputGeneric",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_صحيح": "editor.editor_widgets.EditorAttributeInputInt",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_صحيح_عند_اتريبوت_تشانجيد": "editor.editor_widgets.EditorAttributeInputInt.on_attribute_changed",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_عشري": "editor.editor_widgets.EditorAttributeInputFloat",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_عشري_عند_اتريبوت_تشانجيد": "editor.editor_widgets.EditorAttributeInputFloat.on_attribute_changed",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_كس_حجم": "editor.editor_widgets.EditorAttributeInputCssSize",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_كس_حجم_ضبط_قيمة": "editor.editor_widgets.EditorAttributeInputCssSize.set_value",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_كس_حجم_ونتشانج": "editor.editor_widgets.EditorAttributeInputCssSize.onchange",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_كولور": "editor.editor_widgets.EditorAttributeInputColor",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_كولور_إلى_نص": "editor.editor_widgets.EditorAttributeInputColor.to_str",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_كولور_ضبط_قيمة": "editor.editor_widgets.EditorAttributeInputColor.set_value",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_كولور_فروم_نص": "editor.editor_widgets.EditorAttributeInputColor.from_str",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_كولور_ونتشانج": "editor.editor_widgets.EditorAttributeInputColor.onchange",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_ملف": "editor.editor_widgets.EditorAttributeInputFile",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_ملف_ملف_ديالوج_كونفيرميد": "editor.editor_widgets.EditorAttributeInputFile.file_dialog_confirmed",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_ورل": "editor.editor_widgets.EditorAttributeInputUrl",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_ورل_ضبط_قيمة": "editor.editor_widgets.EditorAttributeInputUrl.set_value",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_ورل_عند_ملف_سيليكتيون_بت_بريسيد": "editor.editor_widgets.EditorAttributeInputUrl.on_file_selection_bt_pressed",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوت_ينبوت_ورل_ملف_ديالوج_كونفيرميد": "editor.editor_widgets.EditorAttributeInputUrl.file_dialog_confirmed",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوتيس": "editor.editor_widgets.EditorAttributes",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوتيس_جمّع": "editor.editor_widgets.EditorAttributesGroup",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوتيس_جمّع_ألحق": "editor.editor_widgets.EditorAttributesGroup.append",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوتيس_جمّع_احذف_تشيلد": "editor.editor_widgets.EditorAttributesGroup.remove_child",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوتيس_جمّع_افتح_أغلق": "editor.editor_widgets.EditorAttributesGroup.openClose",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوتيس_حدّث_ويدجيت": "editor.editor_widgets.EditorAttributes.update_widget",
    "يديتور_يديتور_ويدجيتس_يديتور_اتريبوتيس_ضبط_ويدجيت": "editor.editor_widgets.EditorAttributes.set_widget",
    "يديتور_يديتور_ويدجيتس_يديتور_ملف_ساف_ديالوج": "editor.editor_widgets.EditorFileSaveDialog",
    "يديتور_يديتور_ويدجيتس_يديتور_ملف_ساف_ديالوج_أضف_فيلينبوت_فيلد": "editor.editor_widgets.EditorFileSaveDialog.add_fileinput_field",
    "يديتور_يديتور_ويدجيتس_يديتور_ملف_ساف_ديالوج_جلب_فيلينبوت_قيمة": "editor.editor_widgets.EditorFileSaveDialog.get_fileinput_value",
    "يديتور_يديتور_ويدجيتس_يديتور_ملف_ساف_ديالوج_شو": "editor.editor_widgets.EditorFileSaveDialog.show",
    "يديتور_يديتور_ويدجيتس_يديتور_ملف_ساف_ديالوج_عند_ينتير_مفتاح_بريسيد": "editor.editor_widgets.EditorFileSaveDialog.on_enter_key_pressed",
    "يديتور_يديتور_ويدجيتس_يديتور_ملف_ساف_ديالوج_كونفيرم_قيمة": "editor.editor_widgets.EditorFileSaveDialog.confirm_value",
    "يديتور_يديتور_ويدجيتس_يديتور_ملف_سيليكتيون_ديالوج": "editor.editor_widgets.EditorFileSelectionDialog",
    "يديتور_يديتور_ويدجيتس_يديتور_ملف_سيليكتيون_ديالوج_شو": "editor.editor_widgets.EditorFileSelectionDialog.show",
    "يديتور_يديتور_ويدجيتس_ينستانسيس_تري": "editor.editor_widgets.InstancesTree",
    "يديتور_يديتور_ويدجيتس_ينستانسيس_تري_ألحق_ينستانسيس_فروم_تري": "editor.editor_widgets.InstancesTree.append_instances_from_tree",
    "يديتور_يديتور_ويدجيتس_ينستانسيس_تري_ألحق_ينستانك": "editor.editor_widgets.InstancesTree.append_instance",
    "يديتور_يديتور_ويدجيتس_ينستانسيس_تري_سيليكت_ينستانك": "editor.editor_widgets.InstancesTree.select_instance",
    "يديتور_يديتور_ويدجيتس_ينستانسيس_تري_عند_تري_عنصر_سيليكتيد": "editor.editor_widgets.InstancesTree.on_tree_item_selected",
    "يديتور_يديتور_ويدجيتس_ينستانسيس_ويدجيت": "editor.editor_widgets.InstancesWidget",
    "يديتور_يديتور_ويدجيتس_ينستانسيس_ويدجيت_حدّث": "editor.editor_widgets.InstancesWidget.update",
    "يديتور_يديتور_ويدجيتس_ينستانسيس_ويدجيت_سيليكت": "editor.editor_widgets.InstancesWidget.select",
    "يديتور_يديتور_يديتور": "editor.editor.Editor",
    "يديتور_يديتور_يديتور_أضف_ويدجيت_إلى_يديتور": "editor.editor.Editor.add_widget_to_editor",
    "يديتور_يديتور_يديتور_احذف_بوكس_شادو_سيليكتيد_ويدجيت": "editor.editor.Editor.remove_box_shadow_selected_widget",
    "يديتور_يديتور_يديتور_تولبار_احذف_كليكيد": "editor.editor.Editor.toolbar_delete_clicked",
    "يديتور_يديتور_يديتور_ريلود_بروجيكت": "editor.editor.Editor.reload_project",
    "يديتور_يديتور_يديتور_شو_خطأ_ديالوج": "editor.editor.Editor.show_error_dialog",
    "يديتور_يديتور_يديتور_عند_افتح_ديالوج_كونفيرم": "editor.editor.Editor.on_open_dialog_confirm",
    "يديتور_يديتور_يديتور_عند_دراج_ريسيز_نهاية": "editor.editor.Editor.on_drag_resize_end",
    "يديتور_يديتور_يديتور_عند_سناب_جريد_حجم_تشانج": "editor.editor.Editor.on_snap_grid_size_change",
    "يديتور_يديتور_يديتور_عند_ويدجيت_سيليكتيون": "editor.editor.Editor.on_widget_selection",
    "يديتور_يديتور_يديتور_عند_ينستانسيس_ويدجيت_سيليكتيون": "editor.editor.Editor.on_instances_widget_selection",
    "يديتور_يديتور_يديتور_كونفيجور_ويدجيت_فور_يديتينج": "editor.editor.Editor.configure_widget_for_editing",
    "يديتور_يديتور_يديتور_موف_ويدجيت": "editor.editor.Editor.move_widget",
    "يديتور_يديتور_يديتور_مين": "editor.editor.Editor.main",
    "يديتور_يديتور_يديتور_مينو_باست_سيليكتيون_كليكيد": "editor.editor.Editor.menu_paste_selection_clicked",
    "يديتور_يديتور_يديتور_مينو_بروجيكت_إعداد_كليكيد": "editor.editor.Editor.menu_project_config_clicked",
    "يديتور_يديتور_يديتور_مينو_بيكام_ا_سبونسور": "editor.editor.Editor.menu_became_a_sponsor",
    "يديتور_يديتور_يديتور_مينو_جديد_كليكيد": "editor.editor.Editor.menu_new_clicked",
    "يديتور_يديتور_يديتور_مينو_ساف_كليكيد": "editor.editor.Editor.menu_save_clicked",
    "يديتور_يديتور_يديتور_مينو_ساف_ويدجيت_كليكيد": "editor.editor.Editor.menu_save_widget_clicked",
    "يديتور_يديتور_يديتور_مينو_كوت_سيليكتيون_كليكيد": "editor.editor.Editor.menu_cut_selection_clicked",
    "يديتور_يديتور_يديتور_مينو_يكسبورت_ويدجيت_كليكيد": "editor.editor.Editor.menu_export_widget_clicked",
    "يديتور_يديتور_يديتور_ونكيدون": "editor.editor.Editor.onkeydown",
    "يديتور_يديتور_يديتور_ونلود": "editor.editor.Editor.onload",
    "يديتور_يديتور_يديتور_يدل": "editor.editor.Editor.idle",
}

PYTHON_EDITOR_CONSTS = {
    "يديتور_يديتور_ويدجيتس_بروجيكت_كونفيجوراتيون_ديالوج_KEY_PORT": "editor.editor_widgets.ProjectConfigurationDialog.KEY_PORT",
    "يديتور_يديتور_ويدجيتس_بروجيكت_كونفيجوراتيون_ديالوج_KEY_PRJ_NAME": "editor.editor_widgets.ProjectConfigurationDialog.KEY_PRJ_NAME",
    "يديتور_يديتور_ويدجيتس_بروجيكت_كونفيجوراتيون_ديالوج_KEY_START_بروسير": "editor.editor_widgets.ProjectConfigurationDialog.KEY_START_BROWSER",
    "يديتور_يديتور_ويدجيتس_بروجيكت_كونفيجوراتيون_ديالوج_KEY_ادريس": "editor.editor_widgets.ProjectConfigurationDialog.KEY_ADDRESS",
    "يديتور_يديتور_ويدجيتس_بروجيكت_كونفيجوراتيون_ديالوج_KEY_ريساورسيباث": "editor.editor_widgets.ProjectConfigurationDialog.KEY_RESOURCEPATH",
    "يديتور_يديتور_ويدجيتس_بروجيكت_كونفيجوراتيون_ديالوج_KEY_مولتيبل_ينستانك": "editor.editor_widgets.ProjectConfigurationDialog.KEY_MULTIPLE_INSTANCE",
    "يديتور_يديتور_ويدجيتس_بروجيكت_كونفيجوراتيون_ديالوج_KEY_ينابل_CACHE": "editor.editor_widgets.ProjectConfigurationDialog.KEY_ENABLE_CACHE",
    "يديتور_يديتور_يديتور_EVENT_وندروبيد": "editor.editor.Editor.EVENT_ONDROPPPED",
}

IMPORT_MODULES = ['editor', 'editor.editor', 'editor.editor_widgets', 'editor.widgets', 'editor.widgets.toolbox_scheduling']
IMPORT_CHECK = r"(?<![\w.])(?:editor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_EDITOR_HELP = [
    "# python_editor - مكتبة python_editor — مكتبة editor للغة APL للغة APL",
]

_PYTHON_EDITOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_editor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_EDITOR_CONSTS:
        return PYTHON_EDITOR_CONSTS[word]
    if word in PYTHON_EDITOR_FUNCS:
        return PYTHON_EDITOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_EDITOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_EDITOR_TOKEN.sub(_python_editor_replace, text)
