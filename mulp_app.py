import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import math

# i18n Translation Dictionary
TRANSLATIONS = {
    'ja': {
        'title': 'MulP - マルチプロジェクション設計支援ツール',
        'proj_spec': 'プロジェクター仕様',
        'aspect_ratio': 'アスペクト比と解像度',
        'custom_aspect': 'カスタムアスペクト比 (横:縦)',
        'custom_pixels': 'カスタム解像度 (横 x 縦)',
        'screen_spec': 'スクリーン仕様',
        'target_size': '目標スクリーンサイズ (幅 x 高さ) (mm)',
        'throw_dist': '投射距離 (mm)',
        'fit_mode': 'フィットモード',
        'fit_cover': 'カバー (全体を覆う)',
        'fit_width': '幅を合わせる (高さをトリム)',
        'fit_height': '高さを合わせる (幅をトリム)',
        'outputs': '計算結果 (編集・再計算可能)',
        'num_projs': 'プロジェクター台数 (横 x 縦)',
        'proj_size': '1台当たりの投射サイズ (幅 x 高さ) (mm)',
        'lens_ratio': 'レンズ倍率 (投射距離/幅)',
        'overlap_width': '重なり幅 (mm)',
        'overlap_pixels': '重なり画素数 (px)',
        'overlap_pct_actual': '実際の重なり割合 (%)',
        'covered_size': '実際のカバーエリア (幅 x 高さ) (mm)',
        'recalculate': '適用・再計算',
        'custom': 'カスタム / その他',
        'error_invalid_input': '入力値が不正です。正の数値を入力してください。',
        'error_title': 'エラー',
        'error_calc_failed': '計算不可能: 条件を満たす配置が見つかりません',
        'visual_schematic': '設置レイアウト シミュレーション',
        'legend_screen': '目標スクリーン',
        'legend_proj': 'プロジェクター投写領域',
        'legend_overlap': '重なり領域 (ブレンディング)',
        'proj_num': 'プロジェクター {}',
        'warning_uncovered': '警告: 目標スクリーンの一部がカバーされていません！',
        'reset': 'リセット',
        'details_title': '詳細シミュレーションレポート',
        'coverage_status': 'スクリーンカバー状態',
        'coverage_ok': '✅ スクリーン全体をカバーしています',
        'coverage_warn': '❌ 目標スクリーンの一部がカバーされていません！',
        'h_overlap_label': '横 (水平)',
        'v_overlap_label': '縦 (垂直)',
        'overlap_status_optimal': '✅ 適正 (10% - 45%)',
        'overlap_status_narrow': '⚠️ 狭すぎる (<10%, ブレンディング困難)',
        'overlap_status_wide': '⚠️ 広すぎる (>45%, 解像度低下)',
        'overlap_status_none': '重なりなし',
        'proj_coords': 'プロジェクター設置座標 (画面左上基準)',
        'overlap_dir': '区分',
        'overlap_width_short': '幅(mm)',
        'overlap_pixels_short': '画素(px)',
        'overlap_pct_short': '割合(%)',
        'lock_label': 'ロック',
        'total_pixels_title': '全プロジェクター投射領域 ピクセル数',
        'total_pixels_gross': '合計 (重複込み)',
        'total_pixels_net': '実効 (重複除く)',
        'effective_px_title': '有効ピクセルサイズ (目標スクリーン内)',
        'effective_px_overlap': '重なり',
    },
    'en': {
        'title': 'MulP - Multi-Projection Design Assistant',
        'proj_spec': 'Projector Specifications',
        'aspect_ratio': 'Aspect Ratio & Resolution',
        'custom_aspect': 'Custom Aspect Ratio (W:H)',
        'custom_pixels': 'Custom Resolution (W x H)',
        'screen_spec': 'Screen Specifications',
        'target_size': 'Target Screen Size (W x H) (mm)',
        'throw_dist': 'Throw Distance (mm)',
        'fit_mode': 'Fit Mode',
        'fit_cover': 'Cover (Fill Entire Screen)',
        'fit_width': 'Fit Width (Trim Height)',
        'fit_height': 'Fit Height (Trim Width)',
        'outputs': 'Calculation Outputs (Editable)',
        'num_projs': 'Number of Projectors (H x V)',
        'proj_size': 'Projection Size per Projector (W x H) (mm)',
        'lens_ratio': 'Lens Throw Ratio (Throw/W)',
        'overlap_width': 'Overlap Width (mm)',
        'overlap_pixels': 'Overlap Pixels (px)',
        'overlap_pct_actual': 'Actual Overlap (%)',
        'covered_size': 'Actual Covered Area (W x H) (mm)',
        'recalculate': 'Apply & Recalculate',
        'custom': 'Custom / Other',
        'error_invalid_input': 'Invalid input values. Please enter positive numbers.',
        'error_title': 'Error',
        'error_calc_failed': 'Calculation impossible: no configuration satisfies the conditions',
        'visual_schematic': 'Layout Simulation',
        'legend_screen': 'Target Screen',
        'legend_proj': 'Projector Area',
        'legend_overlap': 'Overlap Zone (Blending)',
        'proj_num': 'Projector {}',
        'warning_uncovered': 'Warning: Parts of the target screen are not covered!',
        'reset': 'Reset',
        'details_title': 'Detailed Simulation Report',
        'coverage_status': 'Screen Coverage Status',
        'coverage_ok': '✅ Screen is fully covered',
        'coverage_warn': '❌ Part of target screen is not covered!',
        'h_overlap_label': 'H-Overlap',
        'v_overlap_label': 'V-Overlap',
        'overlap_status_optimal': '✅ Optimal (10% - 45%)',
        'overlap_status_narrow': '⚠️ Too Narrow (<10%, blending issues)',
        'overlap_status_wide': '⚠️ Too Wide (>45%, resolution loss)',
        'overlap_status_none': 'No overlap',
        'proj_coords': 'Projector Coordinates (from screen top-left)',
        'overlap_dir': 'Dir',
        'overlap_width_short': 'Width(mm)',
        'overlap_pixels_short': 'Pixels(px)',
        'overlap_pct_short': 'Ratio(%)',
        'lock_label': 'Lock',
        'total_pixels_title': 'Total Projection Pixels',
        'total_pixels_gross': 'Gross (incl. overlap)',
        'total_pixels_net': 'Net (excl. overlap)',
        'effective_px_title': 'Effective Pixel Size (within target screen)',
        'effective_px_overlap': 'Overlap',
    },
    'zh': {
        'title': 'MulP - 多投影设计辅助工具',
        'proj_spec': '投影机规格',
        'aspect_ratio': '宽高比与分辨率',
        'custom_aspect': '自定义宽高比 (宽:高)',
        'custom_pixels': '自定义分辨率 (宽 x 高)',
        'screen_spec': '屏幕规格',
        'target_size': '目标屏幕尺寸 (宽 x 高) (毫米)',
        'throw_dist': '投射距离 (毫米)',
        'fit_mode': '适应模式',
        'fit_cover': '覆盖 (填满整个屏幕)',
        'fit_width': '适应宽度 (裁剪高度)',
        'fit_height': '适应高度 (裁剪宽度)',
        'outputs': '计算结果 (可编辑/重新计算)',
        'num_projs': '投影机数量 (横向 x 纵向)',
        'proj_size': '单台投影尺寸 (宽 x 高) (毫米)',
        'lens_ratio': '镜头投射比 (投射距离/宽度)',
        'overlap_width': '重叠宽度 (毫米)',
        'overlap_pixels': '重叠像素 (像素)',
        'overlap_pct_actual': '实际重叠比例 (%)',
        'covered_size': '实际覆盖区域 (宽 x 高) (毫米)',
        'recalculate': '应用并重新计算',
        'custom': '自定义 / 其他',
        'error_invalid_input': '输入无效。请输入正数值。',
        'error_title': '错误',
        'error_calc_failed': '计算不可能：未找到满足条件的布局',
        'visual_schematic': '布局模拟',
        'legend_screen': '目标屏幕',
        'legend_proj': '投影机投影区域',
        'legend_overlap': '重叠区域',
        'proj_num': '投影机 {}',
        'warning_uncovered': '警告：目标屏幕的某些部分未被覆盖！',
        'reset': '重置',
        'details_title': '详细仿真报告',
        'coverage_status': '屏幕覆盖状态',
        'coverage_ok': '✅ 已完全覆盖屏幕',
        'coverage_warn': '❌ 目标屏幕的某些部分未被覆盖！',
        'h_overlap_label': '横向重叠',
        'v_overlap_label': '纵向重叠',
        'overlap_status_optimal': '✅ 适宜 (10% - 45%)',
        'overlap_status_narrow': '⚠️ 过窄 (<10%, 融合困难)',
        'overlap_status_wide': '⚠️ 过宽 (>45%, 分辨率浪费)',
        'overlap_status_none': '无重叠',
        'proj_coords': '投影机坐标范围 (以屏幕左上角为原点)',
        'overlap_dir': '方向',
        'overlap_width_short': '宽(mm)',
        'overlap_pixels_short': '像素(px)',
        'overlap_pct_short': '比例(%)',
        'lock_label': '锁定',
        'total_pixels_title': '全部投影区域像素数',
        'total_pixels_gross': '合计（含重叠）',
        'total_pixels_net': '有效（除重叠）',
        'effective_px_title': '有效像素大小（目标屏幕内）',
        'effective_px_overlap': '重叠',
    },
    'ko': {
        'title': 'MulP - 멀티 프로젝션 설계 지원 도구',
        'proj_spec': '프로젝터 사양',
        'aspect_ratio': '화면 비율 및 해상도',
        'custom_aspect': '사용자 정의 비율 (가로:세로)',
        'custom_pixels': '사용자 정의 해상도 (가로 x 세로)',
        'screen_spec': '스크린 사양',
        'target_size': '목표 스크린 크기 (가로 x 세로) (mm)',
        'throw_dist': '투사 거리 (mm)',
        'fit_mode': '적합 모드',
        'fit_cover': '커버 (전체 채우기)',
        'fit_width': '너비 맞춤 (높이 트리밍)',
        'fit_height': '높이 맞춤 (너비 트리밍)',
        'outputs': '계산 결과 (편집 및 재계산 가능)',
        'num_projs': '프로젝터 수 (가로 x 세로)',
        'proj_size': '개별 투사 크기 (가로 x 세로) (mm)',
        'lens_ratio': '렌즈 투사비 (투사 거리/가로)',
        'overlap_width': '겹침 너비 (mm)',
        'overlap_pixels': '겹침 화소수 (px)',
        'overlap_pct_actual': '실제 겹침 비율 (%)',
        'covered_size': '실제 커버 영역 (가로 x 세로) (mm)',
        'recalculate': '적용 및 재계산',
        'custom': '사용자 정의 / 기타',
        'error_invalid_input': '입력값이 올바르지 않습니다. 양의 숫자를 입력하십시오.',
        'error_title': '오류',
        'error_calc_failed': '계산 불가능: 조건을 만족하는 배치를 찾을 수 없습니다',
        'visual_schematic': '배치 시뮬레이션',
        'canvas_legend_screen': '목표 스크린',
        'canvas_legend_proj': '프로젝터 투사 영역',
        'canvas_legend_overlap': '겹침 영역',
        'proj_num': '프로젝터 {}',
        'warning_uncovered': '경고: 목표 스크린의 일부가 커버되지 않았습니다!',
        'reset': '초기화',
        'details_title': '상세 시뮬레이션 보고서',
        'coverage_status': '스크린 커버 상태',
        'coverage_ok': '✅ 스크린 전체가 커버되었습니다',
        'coverage_warn': '❌ 목표 스크린의 일부가 커버되지 않았습니다!',
        'h_overlap_label': '가로 겹침',
        'v_overlap_label': '세로 겹침',
        'overlap_status_optimal': '✅ 적정 (10% - 45%)',
        'overlap_status_narrow': '⚠️ 너무 좁음 (<10%, 블렌딩 불량)',
        'overlap_status_wide': '⚠️ 너무 넓음 (>45%, 해상도 낭비)',
        'overlap_status_none': '겹침 없음',
        'proj_coords': '프로젝터 투사 좌표 (스크린 좌측 상단 기준)',
        'overlap_dir': '구분',
        'overlap_width_short': '가로(mm)',
        'overlap_pixels_short': '화소(px)',
        'overlap_pct_short': '비율(%)',
        'lock_label': '잠금',
        'total_pixels_title': '전체 프로젝터 투사 영역 픽셀 수',
        'total_pixels_gross': '합계 (중복 포함)',
        'total_pixels_net': '실효 (중복 제외)',
        'effective_px_title': '유효 픽셀 크기 (스크린 내)',
        'effective_px_overlap': '겹침',
    }
}

# Predefined Projector Options
PROJECTOR_PRESETS = [
    ("16:9 (1920x1080 px)", 16/9, 1920, 1080),
    ("16:9 (3840x2160 px)", 16/9, 3840, 2160),
    ("16:10 (1920x1200 px)", 16/10, 1920, 1200),
    ("16:10 (3840x2400 px)", 16/10, 3840, 2400),
    ("4:3 (1024x768 px)", 4/3, 1024, 768),
    ("4:3 (1400x1050 px)", 4/3, 1400, 1050),
    ("4:3 (1600x1200 px)", 4/3, 1600, 1200),
    ("4:3 (2048x1536 px)", 4/3, 2048, 1536)
]

# Color Palette (Catppuccin Mocha inspired theme)
BG_COLOR = "#1e1e2e"
CARD_BG = "#252538"
TEXT_COLOR = "#cdd6f4"
SUBTEXT_COLOR = "#a6adc8"
ACCENT_BLUE = "#89b4fa"
ACCENT_GREEN = "#a6e3a1"
ACCENT_PINK = "#f38ba8"
BORDER_COLOR = "#45475a"
ENTRY_BG = "#313244"
ENTRY_FG = "#cdd6f4"
ACCENT_WARN = "#f9e2af" # Yellow warn

class ModernButton(tk.Button):
    def __init__(self, parent, text_key, command, translations_ref, current_lang_ref, **kwargs):
        self.text_key = text_key
        self.translations = translations_ref
        self.current_lang = current_lang_ref
        
        text = self.translations[self.current_lang.get()][self.text_key]
        
        super().__init__(parent, text=text, command=command, 
                         bg=ACCENT_BLUE, fg="#11111b", 
                         activebackground="#b4befe", activeforeground="#11111b",
                         font=("Segoe UI", 10, "bold"), relief="flat", bd=0, 
                         padx=12, pady=6, cursor="hand2", **kwargs)
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
        
    def on_enter(self, e):
        self.config(bg="#b4befe")
        
    def on_leave(self, e):
        self.config(bg=ACCENT_BLUE)
        
    def update_language(self):
        text = self.translations[self.current_lang.get()][self.text_key]
        self.config(text=text)

class MulPApp(tk.Tk):
    def __init__(self):
        super().__init__()
        
        self.current_lang = tk.StringVar(value='ja')
        self.calc_error_state = False # Tracks if solver failed
        
        # Set Window Title and size
        self.title("MulP - Projection Designer")
        self.geometry("1280x820")
        self.minsize(1050, 750)
        self.configure(bg=BG_COLOR)
        
        # Setup fonts
        self.title_font = ("Segoe UI", 16, "bold")
        self.section_font = ("Segoe UI", 11, "bold")
        self.label_font = ("Segoe UI", 9)
        self.value_font = ("Segoe UI", 9)
        
        # Keep track of widgets that need translation updates
        self.translate_labels = [] # List of tuples: (widget, text_key)
        self.translate_buttons = [] # List of ModernButton instances
        
        self.setup_ui()
        self.reset_to_defaults()
        
        # Bind canvas resize event
        self.canvas.bind("<Configure>", lambda event: self.draw_schematic())
        
    def setup_ui(self):
        # Apply style to Comboboxes globally
        style = ttk.Style()
        style.theme_use('default')
        style.configure("TCombobox", fieldbackground=ENTRY_BG, background=CARD_BG, 
                        foreground=TEXT_COLOR, arrowcolor=ACCENT_BLUE, relief="flat", borderwidth=0)
        style.map("TCombobox", fieldbackground=[("readonly", ENTRY_BG)], foreground=[("readonly", TEXT_COLOR)])

        # Top Bar Frame
        top_bar = tk.Frame(self, bg=BG_COLOR, height=60)
        top_bar.pack(fill="x", padx=20, pady=10)
        
        # App Title
        self.title_label = tk.Label(top_bar, text="", bg=BG_COLOR, fg=TEXT_COLOR, font=self.title_font)
        self.title_label.pack(side="left", pady=10)
        self.translate_labels.append((self.title_label, 'title'))
        
        # Top Bar Right Controls (Reset & Language)
        right_controls = tk.Frame(top_bar, bg=BG_COLOR)
        right_controls.pack(side="right", fill="y", pady=10)
        
        self.reset_btn = ModernButton(right_controls, 'reset', self.reset_to_defaults, TRANSLATIONS, self.current_lang)
        self.reset_btn.pack(side="left", padx=10)
        self.translate_buttons.append(self.reset_btn)
        
        # Language Selector
        self.lang_combobox = ttk.Combobox(right_controls, values=["日本語", "English", "简体中文", "한국어"], state="readonly", width=10)
        self.lang_combobox.set("日本語")
        self.lang_combobox.pack(side="left", padx=5)
        self.lang_combobox.bind("<<ComboboxSelected>>", self.on_language_changed)
        
        # Main Layout Container (Left Pane and Right Pane)
        main_pane = tk.Frame(self, bg=BG_COLOR)
        main_pane.pack(fill="both", expand=True, padx=20, pady=5)
        
        # Left Panel (Inputs and Outputs)
        left_panel = tk.Frame(main_pane, bg=BG_COLOR, width=450)
        left_panel.pack(side="left", fill="both", padx=(0, 10))
        left_panel.pack_propagate(False) # Keep width fixed
        
        # Right Panel (Visual Canvas)
        right_panel = tk.Frame(main_pane, bg=BG_COLOR)
        right_panel.pack(side="right", fill="both", expand=True, padx=(10, 0))
        
        # Set up Left Panel components inside a scrollable canvas/frame
        left_canvas = tk.Canvas(left_panel, bg=BG_COLOR, highlightthickness=0)
        left_scrollbar = ttk.Scrollbar(left_panel, orient="vertical", command=left_canvas.yview)
        self.scrollable_left_frame = tk.Frame(left_canvas, bg=BG_COLOR)
        
        self.scrollable_left_frame.bind(
            "<Configure>",
            lambda e: left_canvas.configure(
                scrollregion=left_canvas.bbox("all")
            )
        )
        
        left_canvas.create_window((0, 0), window=self.scrollable_left_frame, anchor="nw", width=430)
        left_canvas.configure(yscrollcommand=left_scrollbar.set)
        
        left_canvas.pack(side="left", fill="both", expand=True)
        left_scrollbar.pack(side="right", fill="y")
        
        # -- CARD 1: Projector Specifications --
        card1 = tk.Frame(self.scrollable_left_frame, bg=CARD_BG, highlightthickness=1, highlightbackground=BORDER_COLOR, bd=0)
        card1.pack(fill="x", pady=(0, 15), padx=2)
        
        c1_title = tk.Label(card1, text="", bg=CARD_BG, fg=ACCENT_BLUE, font=self.section_font, anchor="w")
        c1_title.pack(fill="x", padx=15, pady=(12, 5))
        self.translate_labels.append((c1_title, 'proj_spec'))
        
        # Aspect Ratio Selector
        ar_label = tk.Label(card1, text="", bg=CARD_BG, fg=TEXT_COLOR, font=self.label_font, anchor="w")
        ar_label.pack(fill="x", padx=15, pady=(5, 2))
        self.translate_labels.append((ar_label, 'aspect_ratio'))
        
        self.ar_combobox = ttk.Combobox(card1, state="readonly")
        self.ar_combobox.pack(fill="x", padx=15, pady=(0, 10))
        self.ar_combobox.bind("<<ComboboxSelected>>", self.on_aspect_preset_changed)
        
        # Custom Aspect fields (Hidden by default)
        self.custom_aspect_frame = tk.Frame(card1, bg=CARD_BG)
        
        aspect_custom_lbl = tk.Label(self.custom_aspect_frame, text="", bg=CARD_BG, fg=SUBTEXT_COLOR, font=self.label_font, anchor="w")
        aspect_custom_lbl.pack(fill="x", pady=(2, 2))
        self.translate_labels.append((aspect_custom_lbl, 'custom_aspect'))
        
        self.custom_aspect_entry = self.create_modern_entry(self.custom_aspect_frame)
        self.custom_aspect_entry.pack(fill="x", pady=(0, 5))
        
        pixel_custom_lbl = tk.Label(self.custom_aspect_frame, text="", bg=CARD_BG, fg=SUBTEXT_COLOR, font=self.label_font, anchor="w")
        pixel_custom_lbl.pack(fill="x", pady=(5, 2))
        self.translate_labels.append((pixel_custom_lbl, 'custom_pixels'))
        
        self.custom_pixel_entry = self.create_modern_entry(self.custom_aspect_frame)
        self.custom_pixel_entry.pack(fill="x", pady=(0, 10))
        
        # -- CARD 2: Screen Specifications --
        card2 = tk.Frame(self.scrollable_left_frame, bg=CARD_BG, highlightthickness=1, highlightbackground=BORDER_COLOR, bd=0)
        card2.pack(fill="x", pady=(0, 15), padx=2)
        
        c2_title = tk.Label(card2, text="", bg=CARD_BG, fg=ACCENT_BLUE, font=self.section_font, anchor="w")
        c2_title.pack(fill="x", padx=15, pady=(12, 5))
        self.translate_labels.append((c2_title, 'screen_spec'))
        
        # Fit Mode Selector
        fit_lbl = tk.Label(card2, text="", bg=CARD_BG, fg=TEXT_COLOR, font=self.label_font, anchor="w")
        fit_lbl.pack(fill="x", padx=15, pady=(5, 2))
        self.translate_labels.append((fit_lbl, 'fit_mode'))
        
        self.fit_combobox = ttk.Combobox(card2, state="readonly")
        self.fit_combobox.pack(fill="x", padx=15, pady=(0, 10))
        self.fit_combobox.bind("<<ComboboxSelected>>", lambda e: self.calculate_forward())
        
        # Target Size (Width x Height) (mm)
        ts_lbl = tk.Label(card2, text="", bg=CARD_BG, fg=TEXT_COLOR, font=self.label_font, anchor="w")
        ts_lbl.pack(fill="x", padx=15, pady=(5, 2))
        self.translate_labels.append((ts_lbl, 'target_size'))
        
        ts_box = tk.Frame(card2, bg=CARD_BG)
        ts_box.pack(fill="x", padx=15, pady=(0, 10))
        self.entry_target_w = self.create_modern_entry(ts_box, width=15)
        self.entry_target_w.pack(side="left", fill="x", expand=True, padx=(0, 5))
        tk.Label(ts_box, text="x", bg=CARD_BG, fg=TEXT_COLOR, font=self.label_font).pack(side="left", padx=5)
        self.entry_target_h = self.create_modern_entry(ts_box, width=15)
        self.entry_target_h.pack(side="left", fill="x", expand=True, padx=(5, 0))
        
        self.entry_target_w.bind("<FocusOut>", lambda e: self.calculate_forward())
        self.entry_target_w.bind("<Return>", lambda e: self.calculate_forward())
        self.entry_target_h.bind("<FocusOut>", lambda e: self.calculate_forward())
        self.entry_target_h.bind("<Return>", lambda e: self.calculate_forward())
        
        # Throw Distance with Lock checkbutton
        td_lbl = tk.Label(card2, text="", bg=CARD_BG, fg=TEXT_COLOR, font=self.label_font, anchor="w")
        td_lbl.pack(fill="x", padx=15, pady=(5, 2))
        self.translate_labels.append((td_lbl, 'throw_dist'))
        
        td_frame = tk.Frame(card2, bg=CARD_BG)
        td_frame.pack(fill="x", padx=15, pady=(0, 10))
        self.entry_throw_dist = self.create_modern_entry(td_frame)
        self.entry_throw_dist.pack(side="left", fill="x", expand=True, padx=(0, 5))
        self.entry_throw_dist.bind("<FocusOut>", lambda e: self.calculate_forward())
        self.entry_throw_dist.bind("<Return>", lambda e: self.calculate_forward())
        
        self.lock_D_var = tk.BooleanVar(value=False)
        self.lock_D_check = tk.Checkbutton(td_frame, text="🔒", variable=self.lock_D_var, bg=CARD_BG, fg=TEXT_COLOR,
                                           selectcolor=CARD_BG, activebackground=CARD_BG, activeforeground=TEXT_COLOR,
                                           font=self.label_font, bd=0, highlightthickness=0, command=lambda: self.calculate_forward())
        self.lock_D_check.pack(side="right")

        # -- CARD 3: Calculated Outputs (Editable) --
        card3 = tk.Frame(self.scrollable_left_frame, bg=CARD_BG, highlightthickness=1, highlightbackground=BORDER_COLOR, bd=0)
        card3.pack(fill="x", pady=(0, 15), padx=2)
        
        c3_title = tk.Label(card3, text="", bg=CARD_BG, fg=ACCENT_BLUE, font=self.section_font, anchor="w")
        c3_title.pack(fill="x", padx=15, pady=(12, 5))
        self.translate_labels.append((c3_title, 'outputs'))
        
        # Projector Counts (H x V)
        np_lbl = tk.Label(card3, text="", bg=CARD_BG, fg=TEXT_COLOR, font=self.label_font, anchor="w")
        np_lbl.pack(fill="x", padx=15, pady=(5, 2))
        self.translate_labels.append((np_lbl, 'num_projs'))
        
        np_box = tk.Frame(card3, bg=CARD_BG)
        np_box.pack(fill="x", padx=15, pady=(0, 10))
        self.entry_count_x = self.create_modern_entry(np_box, width=15)
        self.entry_count_x.pack(side="left", fill="x", expand=True, padx=(0, 5))
        tk.Label(np_box, text="x", bg=CARD_BG, fg=TEXT_COLOR, font=self.label_font).pack(side="left", padx=5)
        self.entry_count_y = self.create_modern_entry(np_box, width=15)
        self.entry_count_y.pack(side="left", fill="x", expand=True, padx=(5, 5))
        
        self.lock_N_var = tk.BooleanVar(value=False)
        self.lock_N_check = tk.Checkbutton(np_box, text="🔒", variable=self.lock_N_var, bg=CARD_BG, fg=TEXT_COLOR,
                                           selectcolor=CARD_BG, activebackground=CARD_BG, activeforeground=TEXT_COLOR,
                                           font=self.label_font, bd=0, highlightthickness=0, command=lambda: self.calculate_forward())
        self.lock_N_check.pack(side="right")
        
        # Single Projection Size
        ps_lbl = tk.Label(card3, text="", bg=CARD_BG, fg=TEXT_COLOR, font=self.label_font, anchor="w")
        ps_lbl.pack(fill="x", padx=15, pady=(5, 2))
        self.translate_labels.append((ps_lbl, 'proj_size'))
        
        ps_box = tk.Frame(card3, bg=CARD_BG)
        ps_box.pack(fill="x", padx=15, pady=(0, 10))
        self.entry_proj_w = self.create_modern_entry(ps_box, width=15)
        self.entry_proj_w.pack(side="left", fill="x", expand=True, padx=(0, 5))
        tk.Label(ps_box, text="x", bg=CARD_BG, fg=TEXT_COLOR, font=self.label_font).pack(side="left", padx=5)
        self.entry_proj_h = self.create_modern_entry(ps_box, width=15)
        self.entry_proj_h.pack(side="left", fill="x", expand=True, padx=(5, 0))
        
        # Lens Ratio with Lock Checkbutton
        lr_lbl = tk.Label(card3, text="", bg=CARD_BG, fg=TEXT_COLOR, font=self.label_font, anchor="w")
        lr_lbl.pack(fill="x", padx=15, pady=(5, 2))
        self.translate_labels.append((lr_lbl, 'lens_ratio'))
        
        lr_frame = tk.Frame(card3, bg=CARD_BG)
        lr_frame.pack(fill="x", padx=15, pady=(0, 10))
        self.entry_lens_ratio = self.create_modern_entry(lr_frame)
        self.entry_lens_ratio.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        self.lock_L_var = tk.BooleanVar(value=False)
        self.lock_L_check = tk.Checkbutton(lr_frame, text="🔒", variable=self.lock_L_var, bg=CARD_BG, fg=TEXT_COLOR,
                                           selectcolor=CARD_BG, activebackground=CARD_BG, activeforeground=TEXT_COLOR,
                                           font=self.label_font, bd=0, highlightthickness=0, command=lambda: self.calculate_forward())
        self.lock_L_check.pack(side="right")
        
        # Overlap Sub-Header Row
        overlap_header_frame = tk.Frame(card3, bg=CARD_BG)
        overlap_header_frame.pack(fill="x", padx=15, pady=(5, 2))
        
        self.lbl_col_dir = tk.Label(overlap_header_frame, text="", bg=CARD_BG, fg=SUBTEXT_COLOR, font=self.label_font, width=12, anchor="w")
        self.lbl_col_dir.pack(side="left")
        self.translate_labels.append((self.lbl_col_dir, 'overlap_dir'))
        
        self.lbl_col_width = tk.Label(overlap_header_frame, text="", bg=CARD_BG, fg=SUBTEXT_COLOR, font=self.label_font, width=10, anchor="w")
        self.lbl_col_width.pack(side="left")
        self.translate_labels.append((self.lbl_col_width, 'overlap_width_short'))
        
        self.lbl_col_px = tk.Label(overlap_header_frame, text="", bg=CARD_BG, fg=SUBTEXT_COLOR, font=self.label_font, width=10, anchor="w")
        self.lbl_col_px.pack(side="left")
        self.translate_labels.append((self.lbl_col_px, 'overlap_pixels_short'))
        
        self.lbl_col_pct = tk.Label(overlap_header_frame, text="", bg=CARD_BG, fg=SUBTEXT_COLOR, font=self.label_font, width=10, anchor="w")
        self.lbl_col_pct.pack(side="left")
        self.translate_labels.append((self.lbl_col_pct, 'overlap_pct_short'))
        
        self.lbl_col_lock = tk.Label(overlap_header_frame, text="", bg=CARD_BG, fg=SUBTEXT_COLOR, font=self.label_font, width=6, anchor="center")
        self.lbl_col_lock.pack(side="right")
        self.translate_labels.append((self.lbl_col_lock, 'lock_label'))

        # Horizontal Overlap Row
        h_overlap_frame = tk.Frame(card3, bg=CARD_BG)
        h_overlap_frame.pack(fill="x", padx=15, pady=(2, 5))
        
        self.lbl_h_overlap_title = tk.Label(h_overlap_frame, text="", bg=CARD_BG, fg=TEXT_COLOR, font=self.label_font, width=12, anchor="w")
        self.lbl_h_overlap_title.pack(side="left")
        self.translate_labels.append((self.lbl_h_overlap_title, 'h_overlap_label'))
        
        self.entry_overlap_width_x = self.create_modern_entry(h_overlap_frame, width=9)
        self.entry_overlap_width_x.pack(side="left", padx=2)
        
        self.entry_overlap_pixels_x = self.create_modern_entry(h_overlap_frame, width=9)
        self.entry_overlap_pixels_x.pack(side="left", padx=2)
        
        self.entry_overlap_pct_x = self.create_modern_entry(h_overlap_frame, width=9)
        self.entry_overlap_pct_x.pack(side="left", padx=2)
        
        self.lock_p_x_var = tk.BooleanVar(value=False)
        self.lock_p_x_check = tk.Checkbutton(h_overlap_frame, text="🔒", variable=self.lock_p_x_var, bg=CARD_BG, fg=TEXT_COLOR,
                                             selectcolor=CARD_BG, activebackground=CARD_BG, activeforeground=TEXT_COLOR,
                                             font=self.label_font, bd=0, highlightthickness=0, command=lambda: self.calculate_forward())
        self.lock_p_x_check.pack(side="right", padx=5)

        # Vertical Overlap Row
        v_overlap_frame = tk.Frame(card3, bg=CARD_BG)
        v_overlap_frame.pack(fill="x", padx=15, pady=(2, 10))
        
        self.lbl_v_overlap_title = tk.Label(v_overlap_frame, text="", bg=CARD_BG, fg=TEXT_COLOR, font=self.label_font, width=12, anchor="w")
        self.lbl_v_overlap_title.pack(side="left")
        self.translate_labels.append((self.lbl_v_overlap_title, 'v_overlap_label'))
        
        self.entry_overlap_width_y = self.create_modern_entry(v_overlap_frame, width=9)
        self.entry_overlap_width_y.pack(side="left", padx=2)
        
        self.entry_overlap_pixels_y = self.create_modern_entry(v_overlap_frame, width=9)
        self.entry_overlap_pixels_y.pack(side="left", padx=2)
        
        self.entry_overlap_pct_y = self.create_modern_entry(v_overlap_frame, width=9)
        self.entry_overlap_pct_y.pack(side="left", padx=2)
        
        self.lock_p_y_var = tk.BooleanVar(value=False)
        self.lock_p_y_check = tk.Checkbutton(v_overlap_frame, text="🔒", variable=self.lock_p_y_var, bg=CARD_BG, fg=TEXT_COLOR,
                                             selectcolor=CARD_BG, activebackground=CARD_BG, activeforeground=TEXT_COLOR,
                                             font=self.label_font, bd=0, highlightthickness=0, command=lambda: self.calculate_forward())
        self.lock_p_y_check.pack(side="right", padx=5)
        
        # Apply/Recalculate Button
        # When D and L are both locked, the projector size is determined by D/L,
        # so we use calculate_forward.  Otherwise use calculate_backward (user edited outputs).
        def on_apply():
            if self.lock_D_var.get() and self.lock_L_var.get():
                self.calculate_forward()
            else:
                self.calculate_backward()
        self.apply_btn = ModernButton(card3, 'recalculate', on_apply, TRANSLATIONS, self.current_lang)
        self.apply_btn.pack(fill="x", padx=15, pady=(10, 15))
        self.translate_buttons.append(self.apply_btn)

        # -- RIGHT PANEL: Visualization Canvas and Details Report --
        # Paned Window to separate Canvas (top) and Details Report (bottom)
        self.pane_container = tk.PanedWindow(right_panel, orient="vertical", bg=BG_COLOR, bd=0, 
                                             sashwidth=4, sashrelief="flat")
        self.pane_container.pack(fill="both", expand=True)
        
        # Top Frame for Simulation Canvas
        sim_container = tk.Frame(self.pane_container, bg=BG_COLOR)
        self.pane_container.add(sim_container, minsize=350)
        
        canvas_title_frame = tk.Frame(sim_container, bg=BG_COLOR)
        canvas_title_frame.pack(fill="x", pady=(0, 5))
        
        canvas_title = tk.Label(canvas_title_frame, text="", bg=BG_COLOR, fg=TEXT_COLOR, font=self.section_font, anchor="w")
        canvas_title.pack(side="left")
        self.translate_labels.append((canvas_title, 'visual_schematic'))
        
        self.warning_label = tk.Label(canvas_title_frame, text="", bg=BG_COLOR, fg=ACCENT_WARN, font=("Segoe UI", 9, "bold"))
        self.warning_label.pack(side="right", padx=10)
        
        legend_frame = tk.Frame(sim_container, bg=BG_COLOR)
        legend_frame.pack(fill="x", pady=(0, 10))
        
        self.create_legend_item(legend_frame, ACCENT_PINK, 'legend_screen', dashed=True)
        self.create_legend_item(legend_frame, ACCENT_BLUE, 'legend_proj')
        self.create_legend_item(legend_frame, ACCENT_GREEN, 'legend_overlap', fill_color="#344e41")
        
        canvas_border = tk.Frame(sim_container, bg=BORDER_COLOR, bd=1)
        canvas_border.pack(fill="both", expand=True)
        
        self.canvas = tk.Canvas(canvas_border, bg="#11111b", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        
        # Bottom Frame for Details Report
        details_container = tk.Frame(self.pane_container, bg=CARD_BG, highlightthickness=1, highlightbackground=BORDER_COLOR, bd=0)
        self.pane_container.add(details_container, minsize=200)
        
        details_title_lbl = tk.Label(details_container, text="", bg=CARD_BG, fg=ACCENT_BLUE, font=self.section_font, anchor="w")
        details_title_lbl.pack(fill="x", padx=15, pady=(10, 5))
        self.translate_labels.append((details_title_lbl, 'details_title'))
        
        details_body = tk.Frame(details_container, bg=CARD_BG)
        details_body.pack(fill="both", expand=True, padx=15, pady=5)
        
        self.verif_frame = tk.Frame(details_body, bg=CARD_BG)
        self.verif_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        self.coords_frame = tk.Frame(details_body, bg=CARD_BG, highlightthickness=1, highlightbackground=BORDER_COLOR)
        self.coords_frame.pack(side="right", fill="both", expand=True, padx=(10, 0))
        
        # Load initial values
        self.update_ui_text()
        
    def create_modern_entry(self, parent, **kwargs):
        return tk.Entry(parent, bg=ENTRY_BG, fg=ENTRY_FG, insertbackground=TEXT_COLOR, 
                        relief="flat", bd=0, highlightthickness=1, 
                        highlightbackground=BORDER_COLOR, highlightcolor=ACCENT_BLUE, 
                        font=self.value_font, **kwargs)
        
    def create_legend_item(self, parent, border_color, text_key, fill_color=None, dashed=False):
        item_frame = tk.Frame(parent, bg=BG_COLOR)
        item_frame.pack(side="left", padx=(0, 15))
        
        icon_canvas = tk.Canvas(item_frame, width=20, height=12, bg=BG_COLOR, highlightthickness=0)
        icon_canvas.pack(side="left", padx=(0, 5))
        
        fill_val = fill_color if fill_color else ""
        dash_val = (3, 3) if dashed else None
        
        icon_canvas.create_rectangle(1, 1, 19, 11, outline=border_color, fill=fill_val, width=1.5, dash=dash_val)
        
        lbl = tk.Label(item_frame, text="", bg=BG_COLOR, fg=TEXT_COLOR, font=self.label_font)
        lbl.pack(side="left")
        self.translate_labels.append((lbl, text_key))

    def update_ui_text(self):
        # Update labels & buttons
        for widget, key in self.translate_labels:
            widget.config(text=TRANSLATIONS[self.current_lang.get()][key])
            
        for btn in self.translate_buttons:
            btn.update_language()
            
        # Update aspect ratio presets combobox content
        presets = []
        for name, r, w, h in PROJECTOR_PRESETS:
            presets.append(name)
        presets.append(TRANSLATIONS[self.current_lang.get()]['custom'])
        
        curr_ar = self.ar_combobox.get()
        self.ar_combobox.config(values=presets)
        
        if curr_ar:
            is_custom = True
            for name, r, w, h in PROJECTOR_PRESETS:
                if curr_ar.startswith(name.split(" ")[0]):
                    self.ar_combobox.set(name)
                    is_custom = False
                    break
            if is_custom:
                self.ar_combobox.set(TRANSLATIONS[self.current_lang.get()]['custom'])
        else:
            self.ar_combobox.set(presets[0])
            
        # Update Fit modes
        fit_modes = [
            TRANSLATIONS[self.current_lang.get()]['fit_cover'],
            TRANSLATIONS[self.current_lang.get()]['fit_width'],
            TRANSLATIONS[self.current_lang.get()]['fit_height']
        ]
        curr_fit = self.fit_combobox.get()
        self.fit_combobox.config(values=fit_modes)
        if curr_fit:
            if "cover" in curr_fit.lower() or "カバー" in curr_fit or "覆盖" in curr_fit or "커버" in curr_fit:
                self.fit_combobox.set(fit_modes[0])
            elif "width" in curr_fit.lower() or "幅" in curr_fit or "宽度" in curr_fit or "너비" in curr_fit:
                self.fit_combobox.set(fit_modes[1])
            else:
                self.fit_combobox.set(fit_modes[2])
        else:
            self.fit_combobox.set(fit_modes[0])
            
        self.draw_schematic()
        self.update_details_report()

    def reset_to_defaults(self):
        # Default Inputs
        self.ar_combobox.current(0) # 16:9 1920x1080
        self.custom_aspect_frame.pack_forget()
        
        self.fit_combobox.current(0) # Cover mode
        
        set_entry_value(self.entry_target_w, 18000.0) # 18m
        set_entry_value(self.entry_target_h, 6000.0)  # 6m
        set_entry_value(self.entry_throw_dist, 20000.0) # 20m
        
        # Reset defaults for overlaps
        set_entry_value(self.entry_overlap_pct_x, 30.0, format_str="{:.2f}")
        set_entry_value(self.entry_overlap_pct_y, 30.0, format_str="{:.2f}")
        
        self.lock_D_var.set(False)
        self.lock_L_var.set(False)
        self.lock_p_x_var.set(False)
        self.lock_p_y_var.set(False)
        self.lock_N_var.set(False)
        
        self.calculate_forward()
        
    def on_language_changed(self, event=None):
        selection = self.lang_combobox.get()
        if selection == "English":
            self.current_lang.set('en')
        elif selection == "简体中文":
            self.current_lang.set('zh')
        elif selection == "한국어":
            self.current_lang.set('ko')
        else:
            self.current_lang.set('ja')
            
        self.update_ui_text()

    def on_aspect_preset_changed(self, event=None):
        selection = self.ar_combobox.get()
        if selection == TRANSLATIONS[self.current_lang.get()]['custom']:
            self.custom_aspect_frame.pack(fill="x", padx=15, pady=5, after=self.ar_combobox)
            set_entry_value(self.custom_aspect_entry, "16:9", format_str="{}")
            set_entry_value(self.custom_pixel_entry, "1920x1080", format_str="{}")
        else:
            self.custom_aspect_frame.pack_forget()
            
        self.calculate_forward()

    def get_projector_specs(self):
        selection = self.ar_combobox.get()
        custom_key = TRANSLATIONS[self.current_lang.get()]['custom']
        
        if selection == custom_key:
            aspect_str = self.custom_aspect_entry.get().strip()
            pixel_str = self.custom_pixel_entry.get().strip()
            
            try:
                if ":" in aspect_str:
                    w_ar, h_ar = map(float, aspect_str.split(":"))
                    r = w_ar / h_ar
                elif "/" in aspect_str:
                    w_ar, h_ar = map(float, aspect_str.split("/"))
                    r = w_ar / h_ar
                else:
                    r = float(aspect_str)
                    
                if "x" in pixel_str:
                    w_px, h_px = map(int, pixel_str.lower().split("x"))
                elif "*" in pixel_str:
                    w_px, h_px = map(int, pixel_str.split("*"))
                else:
                    w_px = int(pixel_str)
                    h_px = int(w_px / r)
                
                if r <= 0 or w_px <= 0 or h_px <= 0:
                    raise ValueError()
                return r, w_px, h_px
            except:
                return 16/9, 1920, 1080
        else:
            for name, r, w, h in PROJECTOR_PRESETS:
                if name == selection:
                    return r, w, h
            return 16/9, 1920, 1080

    def get_fit_mode(self):
        idx = self.fit_combobox.current()
        if idx == 1:
            return 'Fit Width'
        elif idx == 2:
            return 'Fit Height'
        else:
            return 'Cover'

    # Unified Solver for layout configuration and locks
    def solve_projection(self, W_target, H_target, r, D_val, L_val, p_x_val, p_y_val, N_x, N_y, fit_mode, 
                         lock_D, lock_L, lock_p_x, lock_p_y, source='input', w_val=None):
        D = D_val
        L = L_val
        p_target_x = p_x_val / 100.0
        p_target_y = p_y_val / 100.0
        
        if lock_p_x:
            p_x = p_target_x
        else:
            p_target_x = 0.30  # Search default starting point
            
        if lock_p_y:
            p_y = p_target_y
        else:
            p_target_y = 0.30  # Search default starting point
            
        # 1. Determine projector width w
        if source == 'output' and w_val is not None:
            w = w_val
        else:
            if lock_D and lock_L:
                w = D / L
                # N_x / N_y may still be None (auto mode) → estimate from w
                if N_x is None or N_y is None:
                    N_y_calc = 1 if N_y is None else N_y
                    h_tmp = w / r
                    N_x_calc = max(1, math.ceil(1 + (W_target / w - 1) / (1 - p_target_x)))
                    N_x = N_x_calc
                    N_y = N_y_calc
            else:
                # Calculate counts N_x and N_y first if not specified (e.g. forward calculation)
                if N_x is None or N_y is None:
                    N_y_calc = 1 if N_y is None else N_y
                    h_base = H_target / (1 + (N_y_calc - 1) * (1 - p_target_y))
                    w_base = h_base * r
                    N_x_calc = max(1, math.ceil(1 + (W_target / w_base - 1) / (1 - p_target_x)))
                    N_x = N_x_calc
                    N_y = N_y_calc
                    
                w_W = W_target / (1 + (N_x - 1) * (1 - p_target_x))
                w_H = (H_target * r) / (1 + (N_y - 1) * (1 - p_target_y))
                
                if fit_mode == 'Cover':
                    w = max(w_W, w_H)
                elif fit_mode == 'Fit Width':
                    w = w_W
                else: # Fit Height
                    w = w_H
                    
        h = w / r

        
        # 2. Adjust overlaps p_x and p_y  (standard 5%-45% rule always applies)
        both_locked = lock_D and lock_L  # used in step 4
        
        if lock_p_x:
            p_x = p_target_x
        else:
            if N_x > 1:
                p_limit_x = 1 - (W_target / w - 1) / (N_x - 1)
                p_x = max(0.05, min(0.45, p_limit_x))
            else:
                p_x = 0.0
                
        if lock_p_y:
            p_y = p_target_y
        else:
            if N_y > 1:
                p_limit_y = 1 - (H_target / h - 1) / (N_y - 1)
                p_y = max(0.05, min(0.45, p_limit_y))
            else:
                p_y = 0.0
                
        # 3. Calculate actual covered sizes
        W_covered = w * (1 + (N_x - 1) * (1 - p_x))
        H_covered = h * (1 + (N_y - 1) * (1 - p_y))
        
        # 4. Coverage check
        #    When D and L are both locked, w is hardware-fixed → coverage mismatch
        #    (too small OR too large) is intentional; show it visually, don't error.
        TOLERANCE = 0.01
        if not both_locked:
            check_w = fit_mode in ('Cover', 'Fit Width')
            check_h = fit_mode in ('Cover', 'Fit Height')
            if check_w and W_covered < W_target - TOLERANCE:
                raise ValueError("Target screen width is not covered.")
            if check_h and H_covered < H_target - TOLERANCE:
                raise ValueError("Target screen height is not covered.")
            
        # 5. Overlap range constraint (always enforced — 5% to 45%)
        if not lock_p_x:
            if N_x > 1 and not (0.05 - TOLERANCE <= p_x <= 0.45 + TOLERANCE):
                raise ValueError("Calculated horizontal overlap ratio is outside the 5% - 45% range.")
        if not lock_p_y:
            if N_y > 1 and not (0.05 - TOLERANCE <= p_y <= 0.45 + TOLERANCE):
                raise ValueError("Calculated vertical overlap ratio is outside the 5% - 45% range.")

                
        # 6. Calculate throw distance and lens ratios based on locks
        if lock_D and lock_L:
            pass  # w = D/L was set in step 1; nothing to update
        elif lock_D:
            L = D / w
        elif lock_L:
            D = L * w
        else:
            if source == 'output':
                # User edited w directly: keep lens ratio, update throw distance
                D = L * w
            else:
                # Standard input path: keep throw distance, update lens ratio
                L = D / w
                
        if w <= 0 or h <= 0 or D <= 0 or L <= 0:
            raise ValueError("Negative dimensions calculated.")
            
        return {
            'N_x': N_x,
            'N_y': N_y,
            'w': w,
            'h': h,
            'D': D,
            'L': L,
            'p_x': p_x,
            'p_y': p_y,
            'W_covered': W_covered,
            'H_covered': H_covered
        }

    # Forward Calculation: User edited Inputs -> Update Outputs
    def calculate_forward(self):
        self.calc_error_state = False
        
        # Read Inputs
        W_target = get_float(self.entry_target_w)
        H_target = get_float(self.entry_target_h)
        D = get_float(self.entry_throw_dist)
        L = get_float(self.entry_lens_ratio)
        
        # Read separate horizontal/vertical overlap percentages
        p_val_x = get_float_allow_zero(self.entry_overlap_pct_x)
        p_val_y = get_float_allow_zero(self.entry_overlap_pct_y)
        
        lock_D = self.lock_D_var.get()
        lock_L = self.lock_L_var.get()
        lock_p_x = self.lock_p_x_var.get()
        lock_p_y = self.lock_p_y_var.get()
        lock_N = self.lock_N_var.get()
        
        # Check required fields based on locks
        if W_target is None or H_target is None:
            return
            
        if p_val_x is None:
            p_val_x = 30.0
        if p_val_y is None:
            p_val_y = 30.0
            
        if lock_L and L is None:
            return
            
        if (lock_D or not lock_L) and D is None:
            return
            
        r, W_px, H_px = self.get_projector_specs()
        fit_mode = self.get_fit_mode()
        
        N_x = None
        N_y = None
        if lock_N:
            N_x = get_int(self.entry_count_x)
            N_y = get_int(self.entry_count_y)
            if N_x is None or N_y is None:
                lock_N = False
                N_x = None
                N_y = None
                
        try:
            res = self.solve_projection(
                W_target, H_target, r, D, L, p_val_x, p_val_y, N_x, N_y, fit_mode,
                lock_D, lock_L, lock_p_x, lock_p_y, source='input'
            )
            
            # Save overlaps
            self.p_x = res['p_x']
            self.p_y = res['p_y']
            
            # Write back values
            set_entry_value(self.entry_count_x, res['N_x'])
            set_entry_value(self.entry_count_y, res['N_y'])
            set_entry_value(self.entry_proj_w, res['w'])
            set_entry_value(self.entry_proj_h, res['h'])
            set_entry_value(self.entry_throw_dist, res['D'])
            set_entry_value(self.entry_lens_ratio, res['L'], format_str="{:.4f}")
            
            # Horizontal Overlaps
            set_entry_value(self.entry_overlap_width_x, res['w'] * res['p_x'])
            set_entry_value(self.entry_overlap_pixels_x, int(round(W_px * res['p_x'])))
            set_entry_value(self.entry_overlap_pct_x, res['p_x'] * 100.0, format_str="{:.2f}")
            
            # Vertical Overlaps
            set_entry_value(self.entry_overlap_width_y, res['h'] * res['p_y'])
            set_entry_value(self.entry_overlap_pixels_y, int(round(H_px * res['p_y'])))
            set_entry_value(self.entry_overlap_pct_y, res['p_y'] * 100.0, format_str="{:.2f}")
            
            self.update_covered_label(res['W_covered'], res['H_covered'])
            self.warning_label.config(text="", fg=ACCENT_WARN)
            
        except ValueError as e:
            self.calc_error_state = True
            err_msg = TRANSLATIONS[self.current_lang.get()]['error_calc_failed']
            self.warning_label.config(text=err_msg, fg=ACCENT_PINK)
            
        self.draw_schematic()
        self.update_details_report()

    # Backward Calculation: User edited Outputs -> Update Throw Distance
    def calculate_backward(self):
        self.calc_error_state = False
        
        try:
            # Read all outputs
            N_x = get_int(self.entry_count_x)
            N_y = get_int(self.entry_count_y)
            w = get_float(self.entry_proj_w)
            L = get_float(self.entry_lens_ratio)
            p_actual_x = get_float_allow_zero(self.entry_overlap_pct_x)
            p_actual_y = get_float_allow_zero(self.entry_overlap_pct_y)
            
            # Read inputs
            W_target = get_float(self.entry_target_w)
            H_target = get_float(self.entry_target_h)
            D = get_float(self.entry_throw_dist)
            
            if None in [N_x, N_y, w, L, p_actual_x, p_actual_y, W_target, H_target, D]:
                raise ValueError()
                
            r, W_px, H_px = self.get_projector_specs()
            fit_mode = self.get_fit_mode()
            
            lock_D = self.lock_D_var.get()
            lock_L = self.lock_L_var.get()
            lock_p_x = self.lock_p_x_var.get()
            lock_p_y = self.lock_p_y_var.get()
            
            res = self.solve_projection(
                W_target, H_target, r, D, L, p_actual_x, p_actual_y, N_x, N_y, fit_mode,
                lock_D, lock_L, lock_p_x, lock_p_y, source='output', w_val=w
            )
            
            self.p_x = res['p_x']
            self.p_y = res['p_y']
            
            # Write back values
            set_entry_value(self.entry_proj_h, res['h'])
            set_entry_value(self.entry_throw_dist, res['D'])
            set_entry_value(self.entry_lens_ratio, res['L'], format_str="{:.4f}")
            
            # Horizontal Overlaps
            set_entry_value(self.entry_overlap_width_x, res['w'] * res['p_x'])
            set_entry_value(self.entry_overlap_pixels_x, int(round(W_px * res['p_x'])))
            set_entry_value(self.entry_overlap_pct_x, res['p_x'] * 100.0, format_str="{:.2f}")
            
            # Vertical Overlaps
            set_entry_value(self.entry_overlap_width_y, res['h'] * res['p_y'])
            set_entry_value(self.entry_overlap_pixels_y, int(round(H_px * res['p_y'])))
            set_entry_value(self.entry_overlap_pct_y, res['p_y'] * 100.0, format_str="{:.2f}")
            
            self.update_covered_label(res['W_covered'], res['H_covered'])
            self.warning_label.config(text="", fg=ACCENT_WARN)
            
        except ValueError as e:
            self.calc_error_state = True
            err_msg = TRANSLATIONS[self.current_lang.get()]['error_calc_failed']
            self.warning_label.config(text=err_msg, fg=ACCENT_PINK)
            
        self.draw_schematic()
        self.update_details_report()

    def update_covered_label(self, W_covered, H_covered):
        # Store for use in the details report section (label removed from left panel)
        self.W_covered = W_covered
        self.H_covered = H_covered


    def update_details_report(self):
        # Clear frames first
        for widget in self.verif_frame.winfo_children():
            widget.destroy()
        for widget in self.coords_frame.winfo_children():
            widget.destroy()
            
        if self.calc_error_state:
            return
            
        W_target = get_float(self.entry_target_w)
        H_target = get_float(self.entry_target_h)
        N_x = get_int(self.entry_count_x)
        N_y = get_int(self.entry_count_y)
        w = get_float(self.entry_proj_w)
        h = get_float(self.entry_proj_h)
        
        if None in [W_target, H_target, N_x, N_y, w, h]:
            return
            
        p_x = getattr(self, 'p_x', 0.0)
        p_y = getattr(self, 'p_y', 0.0)
        
        W_covered = w * (1 + (N_x - 1) * (1 - p_x))
        H_covered = h * (1 + (N_y - 1) * (1 - p_y))
        
        # 1. Screen Coverage Status
        cov_lbl = tk.Label(self.verif_frame, text=TRANSLATIONS[self.current_lang.get()]['coverage_status'] + ":",
                           bg=CARD_BG, fg=SUBTEXT_COLOR, font=self.label_font, anchor="w")
        cov_lbl.pack(fill="x", pady=(2, 0))

        uncovered = W_covered < W_target - 0.01 or H_covered < H_target - 0.01
        if uncovered:
            cov_status_lbl = tk.Label(self.verif_frame, text=TRANSLATIONS[self.current_lang.get()]['coverage_warn'],
                                      bg=CARD_BG, fg=ACCENT_PINK, font=("Segoe UI", 10, "bold"), anchor="w")
        else:
            cov_status_lbl = tk.Label(self.verif_frame, text=TRANSLATIONS[self.current_lang.get()]['coverage_ok'],
                                      bg=CARD_BG, fg=ACCENT_GREEN, font=("Segoe UI", 10, "bold"), anchor="w")
        cov_status_lbl.pack(fill="x", pady=(0, 8))

        # Helper for overlap status
        def get_overlap_status(p, N):
            if N <= 1:
                return TRANSLATIONS[self.current_lang.get()]['overlap_status_none'], SUBTEXT_COLOR
            pct = p * 100
            if 10.0 <= pct <= 45.0:
                return TRANSLATIONS[self.current_lang.get()]['overlap_status_optimal'], ACCENT_GREEN
            elif pct < 10.0:
                return TRANSLATIONS[self.current_lang.get()]['overlap_status_narrow'], ACCENT_WARN
            else:
                return TRANSLATIONS[self.current_lang.get()]['overlap_status_wide'], ACCENT_PINK

        r, W_px, H_px = self.get_projector_specs()

        # 2. Horizontal Overlap Status
        h_status_lbl = tk.Label(self.verif_frame, text=TRANSLATIONS[self.current_lang.get()]['h_overlap_label'] + ":",
                                bg=CARD_BG, fg=SUBTEXT_COLOR, font=self.label_font, anchor="w")
        h_status_lbl.pack(fill="x", pady=(2, 0))
        h_status_str, h_color = get_overlap_status(p_x, N_x)
        h_details = f"{w * p_x:.1f} mm ({int(round(W_px * p_x))} px) / {p_x*100:.2f}%" if N_x > 1 else "-"
        tk.Label(self.verif_frame, text=f"{h_details}  |  {h_status_str}",
                 bg=CARD_BG, fg=h_color, font=self.value_font, anchor="w").pack(fill="x", pady=(0, 8))

        # 3. Vertical Overlap Status
        v_status_lbl = tk.Label(self.verif_frame, text=TRANSLATIONS[self.current_lang.get()]['v_overlap_label'] + ":",
                                bg=CARD_BG, fg=SUBTEXT_COLOR, font=self.label_font, anchor="w")
        v_status_lbl.pack(fill="x", pady=(2, 0))
        v_status_str, v_color = get_overlap_status(p_y, N_y)
        v_details = f"{h * p_y:.1f} mm ({int(round(H_px * p_y))} px) / {p_y*100:.2f}%" if N_y > 1 else "-"
        tk.Label(self.verif_frame, text=f"{v_details}  |  {v_status_str}",
                 bg=CARD_BG, fg=v_color, font=self.value_font, anchor="w").pack(fill="x", pady=(0, 8))

        lang = self.current_lang.get()
        t = TRANSLATIONS[lang]

        # 4. Total Projection Pixels (全投射領域)
        tk.Label(self.verif_frame, text=t['total_pixels_title'] + ":",
                 bg=CARD_BG, fg=SUBTEXT_COLOR, font=self.label_font, anchor="w").pack(fill="x", pady=(2, 0))

        p_x_eff = getattr(self, 'p_x', 0.0)
        p_y_eff = getattr(self, 'p_y', 0.0)
        net_px_x = int(round(W_px * (1 + (N_x - 1) * (1 - p_x_eff))))
        net_px_y = int(round(H_px * (1 + (N_y - 1) * (1 - p_y_eff))))
        net_px   = net_px_x * net_px_y
        gross_px = N_x * N_y * W_px * H_px
        W_cov = getattr(self, 'W_covered', W_covered)
        H_cov = getattr(self, 'H_covered', H_covered)

        row4 = tk.Frame(self.verif_frame, bg=CARD_BG)
        row4.pack(fill="x", pady=(0, 1))
        tk.Label(row4, text=f"  {net_px_x:,} x {net_px_y:,} px",
                 bg=CARD_BG, fg=ACCENT_GREEN, font=("Segoe UI", 13, "bold"), anchor="w").pack(side="left")
        tk.Label(row4, text=f"  /  {W_cov:.0f} x {H_cov:.0f} mm",
                 bg=CARD_BG, fg=SUBTEXT_COLOR, font=("Segoe UI", 10), anchor="w").pack(side="left")

        def fmt_mp(n):
            return f"{n/1_000_000:.2f} MP  ({n:,} px)"
        tk.Label(self.verif_frame,
                 text=f"  {t['total_pixels_gross']}: {fmt_mp(gross_px)}    {t['total_pixels_net']}: {fmt_mp(net_px)}",
                 bg=CARD_BG, fg=SUBTEXT_COLOR, font=("Segoe UI", 8), anchor="w").pack(fill="x", pady=(0, 10))

        # 5. Effective Pixel Size (目標スクリーン内)
        tk.Label(self.verif_frame, text=t['effective_px_title'] + ":",
                 bg=CARD_BG, fg=SUBTEXT_COLOR, font=self.label_font, anchor="w").pack(fill="x", pady=(2, 0))

        eff_W  = min(W_cov, W_target)
        eff_H  = min(H_cov, H_target)
        eff_px_x = int(round(net_px_x * eff_W / W_cov)) if W_cov > 0 else net_px_x
        eff_px_y = int(round(net_px_y * eff_H / H_cov)) if H_cov > 0 else net_px_y

        row5 = tk.Frame(self.verif_frame, bg=CARD_BG)
        row5.pack(fill="x", pady=(0, 1))
        tk.Label(row5, text=f"  {eff_px_x:,} x {eff_px_y:,} px",
                 bg=CARD_BG, fg=ACCENT_BLUE, font=("Segoe UI", 13, "bold"), anchor="w").pack(side="left")
        tk.Label(row5, text=f"  /  {eff_W:.0f} x {eff_H:.0f} mm",
                 bg=CARD_BG, fg=SUBTEXT_COLOR, font=("Segoe UI", 10), anchor="w").pack(side="left")

        ov_px_x  = int(round(W_px * p_x_eff)) if N_x > 1 else 0
        ov_px_y  = int(round(H_px * p_y_eff)) if N_y > 1 else 0
        h_ov_str = f"横 {ov_px_x:,} px" if N_x > 1 else "横 -"
        v_ov_str = f"縦 {ov_px_y:,} px" if N_y > 1 else "縦 -"
        tk.Label(self.verif_frame,
                 text=f"  {t['effective_px_overlap']}: {h_ov_str} / {v_ov_str}",
                 bg=CARD_BG, fg=SUBTEXT_COLOR, font=("Segoe UI", 8), anchor="w").pack(fill="x", pady=(0, 8))

        # 6. Projector Coordinates Frame (Right Panel of details)

        coords_title = tk.Label(self.coords_frame, text=TRANSLATIONS[self.current_lang.get()]['proj_coords'],
                                bg=ENTRY_BG, fg=TEXT_COLOR, font=self.section_font, pady=5)
        coords_title.pack(fill="x")
        
        # Scrollable area for coordinates
        coords_canvas = tk.Canvas(self.coords_frame, bg=CARD_BG, highlightthickness=0)
        coords_scroll = ttk.Scrollbar(self.coords_frame, orient="vertical", command=coords_canvas.yview)
        coords_list_frame = tk.Frame(coords_canvas, bg=CARD_BG)
        
        coords_list_frame.bind(
            "<Configure>",
            lambda e: coords_canvas.configure(scrollregion=coords_canvas.bbox("all"))
        )
        canvas_window = coords_canvas.create_window((0, 0), window=coords_list_frame, anchor="nw")
        coords_canvas.configure(yscrollcommand=coords_scroll.set)
        coords_canvas.bind('<Configure>', lambda e: coords_canvas.itemconfig(canvas_window, width=e.width))
        
        coords_canvas.pack(side="left", fill="both", expand=True)
        coords_scroll.pack(side="right", fill="y")
        
        # Calculate coordinates
        X_array = (W_target - W_covered) / 2
        Y_array = (H_target - H_covered) / 2
        
        idx = 1
        for j in range(N_y):
            for i in range(N_x):
                x_start = X_array + i * w * (1 - p_x)
                x_end = x_start + w
                y_start = Y_array + j * h * (1 - p_y)
                y_end = y_start + h
                
                proj_lbl = tk.Label(coords_list_frame, 
                                    text=f"P{idx}: X [{x_start:.0f} ~ {x_end:.0f}] mm, Y [{y_start:.0f} ~ {y_end:.0f}] mm",
                                    bg=CARD_BG, fg=TEXT_COLOR, font=self.value_font, anchor="w", padx=10, pady=2)
                proj_lbl.pack(fill="x")
                idx += 1

    def draw_schematic(self):
        self.canvas.delete("all")
        
        c_w = self.canvas.winfo_width()
        c_h = self.canvas.winfo_height()
        if c_w < 10: c_w = 600
        if c_h < 10: c_h = 450
        
        # If solver failed, show big red text on canvas
        if self.calc_error_state:
            err_msg = TRANSLATIONS[self.current_lang.get()]['error_calc_failed']
            self.canvas.create_text(c_w/2, c_h/2, text=err_msg, fill=ACCENT_PINK, font=("Segoe UI", 12, "bold"))
            return
            
        # Read parameters
        W_target = get_float(self.entry_target_w)
        H_target = get_float(self.entry_target_h)
        N_x = get_int(self.entry_count_x)
        N_y = get_int(self.entry_count_y)
        w = get_float(self.entry_proj_w)
        h = get_float(self.entry_proj_h)
        p_actual_x = get_float_allow_zero(self.entry_overlap_pct_x)
        p_actual_y = get_float_allow_zero(self.entry_overlap_pct_y)
        
        if None in [W_target, H_target, N_x, N_y, w, h, p_actual_x, p_actual_y]:
            return
            
        p_x = getattr(self, 'p_x', p_actual_x / 100.0)
        p_y = getattr(self, 'p_y', p_actual_y / 100.0)
        fit_mode = self.get_fit_mode()
        
        # Calculate screen bounds
        W_covered = w * (1 + (N_x - 1) * (1 - p_x))
        H_covered = h * (1 + (N_y - 1) * (1 - p_y))
        
        margin = 50
        print_w = c_w - 2 * margin
        print_h = c_h - 2 * margin
        
        # Projector Grid starting point relative to screen
        X_array = (W_target - W_covered) / 2
        Y_array = (H_target - H_covered) / 2
        
        # Bounding box of screen + projectors
        X_min = min(0, X_array)
        Y_min = min(0, Y_array)
        X_max = max(W_target, X_array + W_covered)
        Y_max = max(H_target, Y_array + H_covered)
        
        box_w = X_max - X_min
        box_h = Y_max - Y_min
        
        if box_w <= 0 or box_h <= 0: return
        
        # Scale factor
        scale_x = print_w / box_w
        scale_y = print_h / box_h
        scale = min(scale_x, scale_y)
        
        # Offsets to center inside print area
        offset_x = margin + (print_w - box_w * scale) / 2 - X_min * scale
        offset_y = margin + (print_h - box_h * scale) / 2 - Y_min * scale
        
        # Helper to convert physical coords to canvas
        def to_canvas(cx, cy):
            return offset_x + cx * scale, offset_y + cy * scale
            
        # Draw Overlap Zones first (so they sit in background)
        for i in range(N_x):
            for j in range(N_y):
                px = X_array + i * w * (1 - p_x)
                py = Y_array + j * h * (1 - p_y)
                
                # Check horizontal overlap with next
                if i < N_x - 1:
                    nx = X_array + (i + 1) * w * (1 - p_x)
                    cx1, cy1 = to_canvas(nx, py)
                    cx2, cy2 = to_canvas(px + w, py + h)
                    self.canvas.create_rectangle(cx1, cy1, cx2, cy2, outline="", fill="#2b4237", stipple="gray25")
                    self.canvas.create_rectangle(cx1, cy1, cx2, cy2, outline=ACCENT_GREEN, width=1)
                
                # Check vertical overlap with next
                if j < N_y - 1:
                    ny = Y_array + (j + 1) * h * (1 - p_y)
                    cx1, cy1 = to_canvas(px, ny)
                    cx2, cy2 = to_canvas(px + w, py + h)
                    self.canvas.create_rectangle(cx1, cy1, cx2, cy2, outline="", fill="#2b4237", stipple="gray25")
                    self.canvas.create_rectangle(cx1, cy1, cx2, cy2, outline=ACCENT_GREEN, width=1)
        
        # Draw Projectors
        for i in range(N_x):
            for j in range(N_y):
                px = X_array + i * w * (1 - p_x)
                py = Y_array + j * h * (1 - p_y)
                
                cx1, cy1 = to_canvas(px, py)
                cx2, cy2 = to_canvas(px + w, py + h)
                
                self.canvas.create_rectangle(cx1, cy1, cx2, cy2, outline=ACCENT_BLUE, width=1.5)
                
                center_x = (cx1 + cx2) / 2
                center_y = (cy1 + cy2) / 2
                proj_num = i + j * N_x + 1
                self.canvas.create_text(center_x, center_y, text=f"P{proj_num}", 
                                         fill=ACCENT_BLUE, font=("Segoe UI", 10, "bold"))
                
                self.canvas.create_text(cx2 - 25, cy2 - 12, text=f"{w/1000:.1f}x{h/1000:.1f}m",
                                         fill=SUBTEXT_COLOR, font=("Segoe UI", 7))

        # Draw trim zones (projector area outside target screen) with hatching
        sc1_px, sc2_py = to_canvas(0, 0)
        sc3_px, sc4_py = to_canvas(W_target, H_target)
        arr_x1, arr_y1 = to_canvas(X_array, Y_array)
        arr_x2, arr_y2 = to_canvas(X_array + W_covered, Y_array + H_covered)
        TRIM_COLOR = "#4a3030"
        TRIM_OUTLINE = "#884444"
        # Top trim
        if arr_y1 < sc2_py:
            self.canvas.create_rectangle(arr_x1, arr_y1, arr_x2, sc2_py,
                                         fill=TRIM_COLOR, outline=TRIM_OUTLINE, stipple="gray50", width=1, dash=(3,3))
            self.canvas.create_text((arr_x1+arr_x2)/2, (arr_y1+sc2_py)/2,
                                    text="▲ トリム", fill=TRIM_OUTLINE, font=("Segoe UI", 8))
        # Bottom trim
        if arr_y2 > sc4_py:
            self.canvas.create_rectangle(arr_x1, sc4_py, arr_x2, arr_y2,
                                         fill=TRIM_COLOR, outline=TRIM_OUTLINE, stipple="gray50", width=1, dash=(3,3))
            self.canvas.create_text((arr_x1+arr_x2)/2, (sc4_py+arr_y2)/2,
                                    text="▼ トリム", fill=TRIM_OUTLINE, font=("Segoe UI", 8))
        # Left trim
        if arr_x1 < sc1_px:
            self.canvas.create_rectangle(arr_x1, arr_y1, sc1_px, arr_y2,
                                         fill=TRIM_COLOR, outline=TRIM_OUTLINE, stipple="gray50", width=1, dash=(3,3))
            self.canvas.create_text((arr_x1+sc1_px)/2, (arr_y1+arr_y2)/2,
                                    text="◀ トリム", fill=TRIM_OUTLINE, font=("Segoe UI", 8))
        # Right trim
        if arr_x2 > sc3_px:
            self.canvas.create_rectangle(sc3_px, arr_y1, arr_x2, arr_y2,
                                         fill=TRIM_COLOR, outline=TRIM_OUTLINE, stipple="gray50", width=1, dash=(3,3))
            self.canvas.create_text((sc3_px+arr_x2)/2, (arr_y1+arr_y2)/2,
                                    text="▶ トリム", fill=TRIM_OUTLINE, font=("Segoe UI", 8))

        # Draw Target Screen border (on top of everything)
        sc1, sc2 = to_canvas(0, 0)
        sc3, sc4 = to_canvas(W_target, H_target)
        self.canvas.create_rectangle(sc1, sc2, sc3, sc4, outline=ACCENT_PINK, width=2.5, dash=(6, 4))
        
        self.canvas.create_text(sc1 + 10, sc2 + 15, text=f"{W_target/1000:.2f} x {H_target/1000:.2f} m",
                                 fill=ACCENT_PINK, font=("Segoe UI", 9, "bold"), anchor="w")
        
        # Draw Dimension arrows & labels
        arrow_y = sc2 - 20
        self.canvas.create_line(sc1, arrow_y, sc3, arrow_y, arrow="both", fill=ACCENT_PINK, width=1.5)
        self.canvas.create_text((sc1 + sc3)/2, arrow_y - 10, text=f"{W_target:.0f} mm", fill=ACCENT_PINK, font=self.label_font)
        
        arrow_x = sc1 - 25
        self.canvas.create_line(arrow_x, sc2, arrow_x, sc4, arrow="both", fill=ACCENT_PINK, width=1.5)
        self.canvas.create_text(arrow_x - 12, (sc2 + sc4)/2, text=f"{H_target:.0f} mm", fill=ACCENT_PINK, font=self.label_font, angle=90)
        
        # Determine uncovered: depends on fit_mode (overflow is intentional for Fit Width/Height)
        uncovered = False
        if fit_mode in ('Cover', 'Fit Width'):
            if (X_array + W_covered) < W_target - 1:
                uncovered = True
        if fit_mode in ('Cover', 'Fit Height'):
            if (Y_array + H_covered) < H_target - 1:
                uncovered = True
            
        if uncovered:
            self.warning_label.config(text=TRANSLATIONS[self.current_lang.get()]['warning_uncovered'], fg=ACCENT_WARN)
        else:
            self.warning_label.config(text="")
            
def set_entry_value(entry_widget, val, format_str="{:.1f}"):
    entry_widget.delete(0, tk.END)
    if isinstance(val, float):
        entry_widget.insert(0, format_str.format(val))
    else:
        entry_widget.insert(0, str(val))

def get_float(entry_widget):
    try:
        val = float(entry_widget.get().strip())
        if val <= 0:
            return None
        return val
    except ValueError:
        return None

def get_float_allow_zero(entry_widget):
    try:
        val = float(entry_widget.get().strip())
        if val < 0:
            return None
        return val
    except ValueError:
        return None

def get_int(entry_widget):
    try:
        val = int(entry_widget.get().strip())
        if val <= 0:
            return None
        return val
    except ValueError:
        return None

if __name__ == "__main__":
    app = MulPApp()
    app.mainloop()
