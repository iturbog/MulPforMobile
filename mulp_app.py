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
        'reset': 'リセット'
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
        'reset': 'Reset'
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
        'reset': '重置'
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
        'reset': '초기화'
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
        self.geometry("1180x820")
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
        self.entry_count_y.pack(side="left", fill="x", expand=True, padx=(5, 0))
        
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
        
        # Overlap Width
        ow_lbl = tk.Label(card3, text="", bg=CARD_BG, fg=TEXT_COLOR, font=self.label_font, anchor="w")
        ow_lbl.pack(fill="x", padx=15, pady=(5, 2))
        self.translate_labels.append((ow_lbl, 'overlap_width'))
        
        self.entry_overlap_width = self.create_modern_entry(card3)
        self.entry_overlap_width.pack(fill="x", padx=15, pady=(0, 10))
        
        # Overlap Pixels
        op_lbl = tk.Label(card3, text="", bg=CARD_BG, fg=TEXT_COLOR, font=self.label_font, anchor="w")
        op_lbl.pack(fill="x", padx=15, pady=(5, 2))
        self.translate_labels.append((op_lbl, 'overlap_pixels'))
        
        self.entry_overlap_pixels = self.create_modern_entry(card3)
        self.entry_overlap_pixels.pack(fill="x", padx=15, pady=(0, 10))
        
        # Actual Overlap % with Lock Checkbutton
        oap_lbl = tk.Label(card3, text="", bg=CARD_BG, fg=TEXT_COLOR, font=self.label_font, anchor="w")
        oap_lbl.pack(fill="x", padx=15, pady=(5, 2))
        self.translate_labels.append((oap_lbl, 'overlap_pct_actual'))
        
        oap_frame = tk.Frame(card3, bg=CARD_BG)
        oap_frame.pack(fill="x", padx=15, pady=(0, 10))
        self.entry_overlap_pct = self.create_modern_entry(oap_frame)
        self.entry_overlap_pct.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        self.lock_p_var = tk.BooleanVar(value=False)
        self.lock_p_check = tk.Checkbutton(oap_frame, text="🔒", variable=self.lock_p_var, bg=CARD_BG, fg=TEXT_COLOR,
                                           selectcolor=CARD_BG, activebackground=CARD_BG, activeforeground=TEXT_COLOR,
                                           font=self.label_font, bd=0, highlightthickness=0, command=lambda: self.calculate_forward())
        self.lock_p_check.pack(side="right")
        
        # Actual Covered Area Display (Label read-only)
        self.covered_lbl = tk.Label(card3, text="", bg=CARD_BG, fg=SUBTEXT_COLOR, font=self.label_font, anchor="w")
        self.covered_lbl.pack(fill="x", padx=15, pady=(5, 2))
        
        # Apply/Recalculate Button
        self.apply_btn = ModernButton(card3, 'recalculate', self.calculate_backward, TRANSLATIONS, self.current_lang)
        self.apply_btn.pack(fill="x", padx=15, pady=(10, 15))
        self.translate_buttons.append(self.apply_btn)

        # -- RIGHT PANEL: Visualization Canvas --
        canvas_title_frame = tk.Frame(right_panel, bg=BG_COLOR)
        canvas_title_frame.pack(fill="x", pady=(0, 5))
        
        canvas_title = tk.Label(canvas_title_frame, text="", bg=BG_COLOR, fg=TEXT_COLOR, font=self.section_font, anchor="w")
        canvas_title.pack(side="left")
        self.translate_labels.append((canvas_title, 'visual_schematic'))
        
        # Warning label for uncover/failed calculations
        self.warning_label = tk.Label(canvas_title_frame, text="", bg=BG_COLOR, fg=ACCENT_WARN, font=("Segoe UI", 9, "bold"))
        self.warning_label.pack(side="right", padx=10)
        
        # Legend frame
        legend_frame = tk.Frame(right_panel, bg=BG_COLOR)
        legend_frame.pack(fill="x", pady=(0, 10))
        
        self.create_legend_item(legend_frame, ACCENT_PINK, 'legend_screen', dashed=True)
        self.create_legend_item(legend_frame, ACCENT_BLUE, 'legend_proj')
        self.create_legend_item(legend_frame, ACCENT_GREEN, 'legend_overlap', fill_color="#344e41")
        
        # Canvas Container with borders
        canvas_border = tk.Frame(right_panel, bg=BORDER_COLOR, bd=1)
        canvas_border.pack(fill="both", expand=True)
        
        self.canvas = tk.Canvas(canvas_border, bg="#11111b", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        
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

    def reset_to_defaults(self):
        # Default Inputs
        self.ar_combobox.current(0) # 16:9 1920x1080
        self.custom_aspect_frame.pack_forget()
        
        self.fit_combobox.current(0) # Cover mode
        
        set_entry_value(self.entry_target_w, 18000.0) # 18m
        set_entry_value(self.entry_target_h, 6000.0)  # 6m
        set_entry_value(self.entry_throw_dist, 20000.0) # 20m
        set_entry_value(self.entry_overlap_pct, 30.0, format_str="{:.2f}") # 30%
        
        self.lock_D_var.set(False)
        self.lock_L_var.set(False)
        self.lock_p_var.set(False)
        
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
    def solve_projection(self, W_target, H_target, r, D_val, L_val, p_val, N_x, N_y, fit_mode, 
                         lock_D, lock_L, lock_p, source='input', w_val=None):
        D = D_val
        L = L_val
        p_target = p_val / 100.0
        
        if lock_p:
            p_x = p_target
            p_y = p_target
        else:
            p_target = 0.30  # Default target search starting point
            
        # 1. Determine projector width w
        if source == 'output' and w_val is not None:
            w = w_val
        else:
            if lock_D and lock_L:
                w = D / L
            else:
                # Calculate counts N_x and N_y first if not specified (e.g. forward calculation)
                if N_x is None or N_y is None:
                    N_y_calc = 1 if N_y is None else N_y
                    h_base = H_target / (1 + (N_y_calc - 1) * (1 - p_target))
                    w_base = h_base * r
                    N_x_calc = max(1, math.ceil(1 + (W_target / w_base - 1) / (1 - p_target)))
                    N_x = N_x_calc
                    N_y = N_y_calc
                    
                w_W = W_target / (1 + (N_x - 1) * (1 - p_target))
                w_H = (H_target * r) / (1 + (N_y - 1) * (1 - p_target))
                
                if fit_mode == 'Cover':
                    w = max(w_W, w_H)
                elif fit_mode == 'Fit Width':
                    w = w_W
                else: # Fit Height
                    w = w_H
                    
        h = w / r
        
        # 2. Adjust overlaps p_x and p_y
        if lock_p:
            p_x = p_target
            p_y = p_target
        else:
            # Adjust overlaps within [0.05, 0.45] to fit W_target and H_target
            if N_x > 1:
                p_limit_x = 1 - (W_target / w - 1) / (N_x - 1)
                p_x = max(0.05, min(0.45, p_limit_x))
            else:
                p_x = 0.05
                
            if N_y > 1:
                p_limit_y = 1 - (H_target / h - 1) / (N_y - 1)
                p_y = max(0.05, min(0.45, p_limit_y))
            else:
                p_y = 0.05
                
        # 3. Calculate actual covered sizes
        W_covered = w * (1 + (N_x - 1) * (1 - p_x))
        H_covered = h * (1 + (N_y - 1) * (1 - p_y))
        
        # 4. Check coverage constraint
        TOLERANCE = 0.01
        if W_covered < W_target - TOLERANCE or H_covered < H_target - TOLERANCE:
            raise ValueError("Target screen is not covered.")
            
        # 5. Check overlap range constraint
        if not lock_p:
            if (N_x > 1 and not (0.05 - TOLERANCE <= p_x <= 0.45 + TOLERANCE)) or \
               (N_y > 1 and not (0.05 - TOLERANCE <= p_y <= 0.45 + TOLERANCE)):
                raise ValueError("Calculated overlap ratio is outside the 5% - 45% range.")
                
        # 6. Calculate throw distance and lens ratios based on locks
        if lock_D and lock_L:
            # Both locked: check if w matches D / L
            if abs(w - D/L) > TOLERANCE:
                raise ValueError("Locked D and L are incompatible with target screen coverage.")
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
        p_val = get_float(self.entry_overlap_pct)
        
        lock_D = self.lock_D_var.get()
        lock_L = self.lock_L_var.get()
        lock_p = self.lock_p_var.get()
        
        # Check required fields based on locks
        if W_target is None or H_target is None or p_val is None:
            return
            
        if lock_L and L is None:
            return
            
        if (lock_D or not lock_L) and D is None:
            return
            
        r, W_px, H_px = self.get_projector_specs()
        fit_mode = self.get_fit_mode()
        
        try:
            res = self.solve_projection(
                W_target, H_target, r, D, L, p_val, None, None, fit_mode,
                lock_D, lock_L, lock_p, source='input'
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
            set_entry_value(self.entry_overlap_width, res['w'] * res['p_x'])
            set_entry_value(self.entry_overlap_pixels, int(round(W_px * res['p_x'])))
            set_entry_value(self.entry_overlap_pct, res['p_x'] * 100.0, format_str="{:.2f}")
            
            self.update_covered_label(res['W_covered'], res['H_covered'])
            self.warning_label.config(text="", fg=ACCENT_WARN)
            
        except ValueError as e:
            self.calc_error_state = True
            err_msg = TRANSLATIONS[self.current_lang.get()]['error_calc_failed']
            self.warning_label.config(text=err_msg, fg=ACCENT_PINK)
            
        self.draw_schematic()

    # Backward Calculation: User edited Outputs -> Update Throw Distance
    def calculate_backward(self):
        self.calc_error_state = False
        
        try:
            # Read all outputs
            N_x = get_int(self.entry_count_x)
            N_y = get_int(self.entry_count_y)
            w = get_float(self.entry_proj_w)
            L = get_float(self.entry_lens_ratio)
            p_actual = get_float(self.entry_overlap_pct)
            
            # Read inputs
            W_target = get_float(self.entry_target_w)
            H_target = get_float(self.entry_target_h)
            D = get_float(self.entry_throw_dist)
            
            if None in [N_x, N_y, w, L, p_actual, W_target, H_target, D]:
                raise ValueError()
                
            r, W_px, H_px = self.get_projector_specs()
            fit_mode = self.get_fit_mode()
            
            lock_D = self.lock_D_var.get()
            lock_L = self.lock_L_var.get()
            lock_p = self.lock_p_var.get()
            
            res = self.solve_projection(
                W_target, H_target, r, D, L, p_actual, N_x, N_y, fit_mode,
                lock_D, lock_L, lock_p, source='output', w_val=w
            )
            
            self.p_x = res['p_x']
            self.p_y = res['p_y']
            
            # Write back values
            set_entry_value(self.entry_proj_h, res['h'])
            set_entry_value(self.entry_throw_dist, res['D'])
            set_entry_value(self.entry_lens_ratio, res['L'], format_str="{:.4f}")
            set_entry_value(self.entry_overlap_width, res['w'] * res['p_x'])
            set_entry_value(self.entry_overlap_pixels, int(round(W_px * res['p_x'])))
            set_entry_value(self.entry_overlap_pct, res['p_x'] * 100.0, format_str="{:.2f}")
            
            self.update_covered_label(res['W_covered'], res['H_covered'])
            self.warning_label.config(text="", fg=ACCENT_WARN)
            
        except ValueError as e:
            self.calc_error_state = True
            err_msg = TRANSLATIONS[self.current_lang.get()]['error_calc_failed']
            self.warning_label.config(text=err_msg, fg=ACCENT_PINK)
            
        self.draw_schematic()

    def update_covered_label(self, W_covered, H_covered):
        text_template = TRANSLATIONS[self.current_lang.get()]['covered_size']
        self.covered_lbl.config(text=f"{text_template}: {W_covered:.1f} x {H_covered:.1f} mm")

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
        p_actual = get_float(self.entry_overlap_pct)
        
        if None in [W_target, H_target, N_x, N_y, w, h, p_actual]:
            return
            
        p_x = getattr(self, 'p_x', p_actual / 100.0)
        p_y = getattr(self, 'p_y', p_actual / 100.0)
        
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

        # Draw Target Screen (on top)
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
        
        uncovered = False
        if X_array > 0 or (X_array + W_covered) < W_target or Y_array > 0 or (Y_array + H_covered) < H_target:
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
