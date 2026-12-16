# App设计词库

按需搜索。例句里的产品和数值只供参考。每条依次列出意图、术语、解释、中英文示例和检查方法。

## 风格组合

### A001 高级、克制 / 编辑式排版＋负空间 / Editorial layout + negative space
用字号和留白区分主次，少用装饰框。
- 中文　设计阅读应用的今日推荐页。首篇用一张横幅图和两行大标题，其余文章只列标题与作者。统一左边线，去掉卡片投影和重复标签。
- EN　Design a daily reading screen. Lead with a wide image and a two-line headline. List only titles and authors below it. Align left edges and remove card shadows and redundant labels.
- 检查　眯眼看能分出头条与列表，去掉插图后阅读顺序依然清楚。

### A002 温暖、治愈 / 暖中性色＋对话式文案 / Warm neutrals + conversational copy
颜色和措辞共同影响一个页面给人的压力。
- 中文　设计「Sleep」的睡前首页。用暖米灰背景、深褐正文和一枚杏色主按钮，标题写“今晚想听什么？”保留上次听的声音，把统计数据留到详情页。
- EN　Design a Sleep bedtime screen with warm greige, dark brown text and one apricot primary button. Ask “What would you like to hear tonight?” Show the last sound played and move statistics to a detail view.
- 检查　第一屏能直接接着听，用户无需先面对评分或打卡提醒。

### A003 未来、有科技感 / 半透明分层＋实时反馈 / Translucent layers + live feedback
透明层保留环境线索，动态信号显示设备正在做什么。
- 中文　设计耳机控制页。在设备图上叠一张半透明面板，降噪强度用可拖动弧线表示，拖动时同步显示数值。背景太花时提高面板不透明度。
- EN　Overlay a translucent panel on a headphone illustration. Use a draggable arc for noise cancellation and update its value during the drag. Increase panel opacity over detailed backgrounds.
- 检查　切换深浅两种设备图，数值与滑块都可见，拖动时两者一致。

### A004 灵动、有生命力 / 响应式动效＋微交互 / Reactive motion + microinteractions
让界面中的小动作回应用户刚刚做的事。
- 中文　给语音日记设计录音反馈。麦克风启动后，圆点随输入音量轻微伸缩，静音时安静下来，保存后收成日期旁的小标记。
- EN　Design feedback for a voice journal. Once recording starts, gently scale a dot with the input level. Let it settle in silence and shrink into a marker beside the date after saving.
- 检查　分别试说话、静音、保存三种情况，反馈能与真实状态对应。

### A005 复古、怀旧 / 拟物化设计＋等宽数字 / Skeuomorphism + tabular figures
借用老设备的外形和动作，同时保持读数稳定。
- 中文　为播客播放器做磁带主题。用两个缓慢旋转的卷轴表示播放，暂停时停转。时间采用等宽数字，保留独立的进度条与倍速入口。
- EN　Give a podcast player a cassette theme. Rotate two reels slowly during playback and stop them on pause. Use tabular figures for time and keep a separate scrubber and speed control.
- 检查　播放时间从 09 跳到 10 时，按钮位置不移动，暂停后卷轴停下。

### A006 自然、松弛 / 有机形态＋低饱和配色 / Organic shapes + muted palette
用不规则曲线柔化边界，操作区仍保持整齐。
- 中文　为散步记录页绘制雾绿山丘背景。让曲线绕开日期和距离，主按钮沿固定边线对齐。用深松绿显示关键数据，空白处保留大片浅色。
- EN　Use muted green hills on a walking log screen. Route the curves around the date and distance, align the main button to the grid and set key figures in deep pine green. Leave open areas of pale space.
- 检查　把距离换成更长的数字，文字仍清楚，曲线没有穿过读数。

### A007 梦幻、空灵 / 网格渐变＋柔光 / Mesh gradient + soft glow
多点渐变形成轻柔的光色过渡。
- 中文　为梦境日记设计封面。让淡紫和浅蓝的渐变集中在右上角，左下角留均匀深色承托标题。只给月亮插图加一圈柔光，正文使用实色。
- EN　Design a dream journal cover. Concentrate lilac and pale blue mesh gradients at the upper right and keep the lower left uniformly dark for the title. Add a soft halo only to the moon and use solid text.
- 检查　把标题换成两行，文字不会进入发亮的区域。

### A008 精密、专业 / 网格对齐＋等宽数字 / Grid alignment + tabular figures
先让人容易对比，再强调关键变化。
- 中文　设计设备监测列表。每行按设备名、读数、单位、趋势排列，数值按小数点对齐，单位单独成列。异常状态同时显示图标和文字。
- EN　Design a device monitor with columns for device, reading, unit and trend. Align tabular figures on the decimal point, separate units and label exceptions with both an icon and text.
- 检查　对比个位和三位数，单位列不跳动，灰度显示也能识别异常。

### A009 可爱、不幼稚 / 角色点缀＋形状呼应 / Character accents + shape repetition
用一个可识别的小细节把角色和控件连起来。
- 中文　为待办清单设计完成状态。让一只小猫头鹰停在空列表底部，勾选框沿用它的圆眼轮廓。任务正文保持常规字体，只在全部完成时出现角色。
- EN　Design the completed state of a task list. Place a small owl at the bottom of the empty list and echo its round eyes in the checkboxes. Use a standard text face and show the owl only when all tasks are done.
- 检查　任务未清空时不占内容空间，清空后“新增任务”仍容易找到。

### A010 安静、沉浸 / 暗色主题＋渐进式披露 / Dark theme + progressive disclosure
先呈现当下要用的功能，其余操作需要时再展开。
- 中文　设计夜间播放页。用深靛蓝背景，常驻曲名、暂停键和剩余时间。点“更多”再展开音源与定时设置，收起时保持播放进度。
- EN　Design a night player on deep indigo. Keep the track title, pause control and time remaining visible. Reveal sources and timer settings under More and preserve playback position when the panel closes.
- 检查　低亮度下能直接暂停，设置收起后进度连续，背景没有持续闪动。

### A011 鲜明、大胆 / 超大字体＋强色对比 / Oversized typography + bold color contrast
让一句话占据主要空间，其他元素让出位置。
- 中文　为音乐节 App 设计今日演出页。用大号黑体把当前舞台名排成两行，背景为明黄，场次按时间纵向排开，用黑底白字标出正在演出的乐队。
- EN　Design today’s festival lineup with an oversized two-line stage name on vivid yellow. Stack sets in time order and highlight the current band in white on black.
- 检查　缩到手机宽度仍能同时看清舞台名和当前演出，不遮挡下一场。

### A012 手作、有故事 / 拼贴插画＋纸张肌理 / Collage illustration + paper texture
把真实记录排成手账，让个性来自内容。
- 中文　设计旅程回顾页。让用户照片、票根剪影和手写日期组成页首拼贴，纸纹只出现在边缘。地点、路线和正文沿同一条左边线排列。
- EN　Build a trip recap with a collage of personal photos, ticket stubs and a handwritten date at the top. Keep paper grain at the edges and align locations, routes and body text on one left margin.
- 检查　换成横图、竖图和缺图三种数据，日期与地点仍完整可读。

## 视觉风格

### A013 想简单，但别像没做完 / 极简主义 / Minimalism
用少量元素和明确的先后顺序表达核心功能。
- 中文　设计专注计时首页，只保留任务名、大号倒计时和开始按钮，把历史记录放进次级入口。
- EN　Design a minimalist focus timer with a task name, a large countdown and a Start button. Give history a secondary link.
- 检查　第一眼能看到剩余时间和开始入口。

### A014 想温柔一点，少些机器感 / 有机设计 / Organic Design
借用自然界的曲线和不规则形态，让画面柔和。
- 中文　为陪伴应用设计欢迎页，用鹅卵石形色块托住角色，让弧线自然延伸到背景，按钮保持规整。
- EN　Frame the companion on a pebble-shaped patch of color. Extend soft curves into the background and keep controls regular.
- 检查　曲线过渡顺畅，按钮边界依然清楚。

### A015 想像翻一本好杂志 / 编辑式设计 / Editorial Design
用标题、导语、图像和留白组织阅读顺序。
- 中文　把每周睡眠回顾做成杂志开篇，用一句结论作大标题，配一张主图，下方展开数据和注释。
- EN　Open the weekly sleep review like a magazine feature, with a headline insight, one hero image, then figures and captions.
- 检查　读者能先说出本周结论，再找到对应数据。

### A016 想做得理性、利落 / 瑞士国际主义风格 / International Typographic Style
依靠网格、无衬线字和非对称排版建立秩序。
- 中文　设计日程总览，用窄栏放时间，宽栏放事件，所有文字左对齐，只用一个强调色标记当前时刻。
- EN　Use a Swiss-style agenda grid with a narrow time column and a wide event column. Set sans-serif type flush left and accent the current time.
- 检查　不同长度的日程都沿同一组基线和列线排列。

### A017 像真的在拨一台收音机 / 拟物设计 / Skeuomorphism
借用真实物件的外观与操作线索。
- 中文　把白噪音调节器做成带刻度的实体旋钮，顶部高光、底部阴影，指针与音量数值同步变化。
- EN　Style the white noise control as a physical dial with ticks, a top highlight and a lower shadow. Match the pointer to the volume readout.
- 检查　旋钮位置、刻度和显示值一一对应。

### A018 想要清爽的纯色界面 / 扁平化设计 / Flat Design
以色块、文字和线条区分功能，弱化立体效果。
- 中文　设计习惯打卡页，用纯色色块、简洁图标和细分隔线组织列表，用勾选符号标出已完成项。
- EN　Build a flat habit tracker with solid fills, simple icons and fine dividers. Mark completed habits with a check.
- 检查　移除阴影后仍能分辨每个条目和完成状态。

### A019 想大胆、直接、有点叛逆 / 新粗野主义 / Neobrutalism
用粗描边、硬投影和强色块营造直率的视觉风格。
- 中文　为创意挑战页设计粗黑边标题框、亮黄色参与按钮和偏移硬阴影，正文区域保持平静。
- EN　Give the creative challenge a bold black title frame, a yellow Join button and a hard offset shadow. Keep the body copy quiet.
- 检查　参与按钮醒目，正文周围没有密集黑框。

### A020 想复古又有精致的仪式感 / 装饰艺术风格 / Art Deco
通过对称构图、扇形纹样和几何细线营造典雅感。
- 中文　设计年度会员纪念页，以墨绿为底，用香槟金细线围出对称扇形边框，中间突出加入年份。
- EN　Create an Art Deco anniversary screen with fine champagne-gold fans on deep green. Center the year the member joined.
- 检查　几何纹样左右均衡，年份不会被装饰线穿过。

### A021 想俏皮，像彩色拼贴 / 孟菲斯风格 / Memphis Design
用跳跃配色、波浪线和几何碎片制造玩心。
- 中文　设计朋友组队邀请页，用珊瑚红、钴蓝和奶黄的波浪线与圆点围住头像，邀请码下方留白。
- EN　Frame team avatars with coral, cobalt and pale yellow squiggles and dots in a Memphis style. Leave space around the invite code.
- 检查　装饰聚集在头像附近，邀请码可以一眼读清。

### A022 想像以前的掌机 / 像素艺术 / Pixel Art
用统一像素网格绘制有阶梯边缘的图形。
- 中文　为习惯养成应用设计像素花园，植物和道具共用网格，按整数倍放大，任务文字使用易读的系统字体。
- EN　Build a pixel-art habit garden. Draw plants and props on one grid, scale by whole numbers and keep task labels in a readable system font.
- 检查　花盆和枝叶的像素颗粒等大，文字边缘清晰。

### A023 想像老电影里的未来控制台 / 复古未来主义 / Retrofuturism
把过去想象的未来科技与现代操作方式组合起来。
- 中文　把录音首页做成复古太空仪表盘，用奶白面板、橙色录音灯和圆弧刻度，录音键放在拇指可及处。
- EN　Style the recorder as a retro space console with ivory panels, an orange recording light and arc scales. Keep Record within thumb reach.
- 检查　面板有年代感，录音状态和时长依旧醒目。

### A024 想热闹丰富，还能一眼抓住重点 / 极繁主义 / Maximalism
主动叠加图案、颜色和字体，用一个焦点统领画面。
- 中文　设计音乐节活动页，把彩色贴纸、手写字和纹理叠在主视觉边缘，为演出时间和购票键留出纯色区。
- EN　Layer stickers, lettering and textures around a maximalist festival poster. Reserve a solid panel for showtime and tickets.
- 检查　遮住周边装饰后，时间与购票入口仍完整可读。

## 版式布局

### A025 页面太挤了 / 留白 / Whitespace
给文字和控件之间留出可感知的空隙。
- 中文　重排晚安页，拉开问候语、睡前建议与播放区的距离，缩短每条建议，让主按钮周围保持空白。
- EN　Open up the bedtime screen with generous space between the greeting, tips and player. Shorten each tip and clear space around Play.
- 检查　三组信息边界清楚，按钮没有贴住正文。

### A026 每块内容都差一点没对齐 / 列网格 / Column Grid
用几条固定的竖向参考线约束元素的位置。
- 中文　为手机账单页建立四列网格，主图表横跨四列，两项摘要各占两列，明细列表沿图表边缘对齐。
- EN　Use a four-column mobile grid for the bill. Span the chart across all four columns and each summary across two. Align the detail list to the chart.
- 检查　图表、摘要和明细共享左右边距。

### A027 上下间距看着乱 / 垂直节奏 / Vertical Rhythm
让行高和模块间距遵循可重复的规律。
- 中文　统一日记页的垂直节奏，以4 个逻辑像素为间距单位，同类段落间距一致，章节间距更大。
- EN　Set a consistent vertical rhythm for the journal using a four-unit spacing scale. Repeat paragraph gaps and widen the breaks between sections.
- 检查　相邻章节的同级标题、正文间距一致。

### A028 东西很多，分不清先看哪儿 / 视觉层级 / Visual Hierarchy
用尺寸、字重和颜色差异标出信息优先级。
- 中文　重排睡眠报告，把总睡眠时长放大，变化趋势放在第二层，记录来源和更新时间用较小字号展示。
- EN　Lead the sleep report with total sleep time, place the trend second and set the source and update time in smaller type.
- 检查　快速扫一眼能按时长、趋势、来源的顺序读到信息。

### A029 不想每一块都加边框 / 接近原则 / Law of Proximity
通过距离告诉读者哪些元素属于同一组。
- 中文　重新组织设备设置页，让开关、标题和说明彼此靠近，组间留出更大的空隙，去掉多余的卡片边框。
- EN　Group each device toggle tightly with its title and note. Widen gaps between groups and remove redundant card outlines.
- 检查　每句说明都能明确归到对应开关。

### A030 页面太对称，显得呆板 / 非对称平衡 / Asymmetrical Balance
让大小不同的元素在画面两侧形成视觉平衡。
- 中文　设计陪伴首页，将较大的角色放在左下角，用右上角的问候语与天气图标平衡画面，中间留出呼吸区。
- EN　Place the companion low on the left and balance it with a greeting and weather icon high on the right. Leave the center open.
- 检查　角色、问候语互相呼应，左右都没有拥挤感。

### A031 想让风景铺满屏幕 / 出血式布局 / Full-Bleed Layout
让图片延伸到画面边缘，扩大场景的沉浸感。
- 中文　让森林助眠图延伸至屏幕四边，保留树屋作为裁切焦点，标题和播放控件收进安全区域。
- EN　Run the forest sleep scene edge to edge. Anchor the crop on the treehouse and keep the title and playback controls inside the safe area.
- 检查　宽窄屏都能看到树屋，状态栏不会盖住标题。

### A032 多个功能想放在一屏里 / 便当盒布局 / Bento Grid
用大小不一且边缘对齐的模块组织多种内容。
- 中文　将今日计划做成便当盒布局，下一场会议占一块大区域，待办和计时器用两个小块，统一模块间距。
- EN　Arrange today's plan in a bento grid with a large next-meeting tile and smaller tiles for tasks and the timer. Keep gutters even.
- 检查　模块边缘对齐，会议区最醒目。

### A033 图片长短不一，不想裁掉 / 瀑布流布局 / Masonry Layout
把不同高度的内容依次放入当前较短的一列。
- 中文　为灵感收藏页设计双列瀑布流，保留原图比例，预留图片高度，标题放在各自图片下方。
- EN　Use a two-column masonry feed for saved ideas. Preserve image ratios, reserve image heights and put each caption below its image.
- 检查　横竖图均完整显示，图片加载时卡片不跳位。

### A034 想一边看图一边读说明 / 图文分栏 / Split Layout
为相关的两类信息各自分配稳定的空间。
- 中文　为平板设备配对页设计左右分栏，左侧展示配件示意图，右侧放操作步骤，窄屏改为上下排列。
- EN　Split the tablet pairing view into an accessory diagram on the left and steps on the right. Stack the sections on narrow screens.
- 检查　旋转屏幕后，步骤依旧紧跟对应示意图。

### A035 我想一眼看到封面主角 / 视觉焦点 / Focal Point
利用背景与主体的差异引导第一眼的注意力。
- 中文　让晚安故事封面的月亮成为唯一亮点，周围树木降低明度和细节，标题沿暗部排开。
- EN　Make the moon the focal point of the bedtime story cover. Darken and simplify nearby trees and set the title against a quiet shadow.
- 检查　缩成小图后仍能马上认出月亮和书名。

### A036 屏幕变宽就浪费很多空间 / 自适应布局 / Adaptive Layout
根据可用宽度切换布局结构，保留同一套内容。
- 中文　设计自适应笔记应用，手机上列表与编辑页分别显示，宽屏并排显示，切换时保留当前笔记和光标。
- EN　Show the notes list and editor separately on phones and side by side on wide screens. Preserve the selected note and cursor on resize.
- 检查　改变窗口宽度后，笔记内容和编辑位置都保留。

## 色彩搭配

### A037 颜色太扎眼，想安静些 / 低饱和配色 / Muted Color Palette
降低颜色的鲜艳程度，保留明暗差别。
- 中文　把冥想页的鲜绿改成灰绿，背景用浅雾灰，标题用深松绿，保留清晰的播放键轮廓。
- EN　Use muted sage instead of bright green for meditation. Pair mist gray with deep pine text and give Play a clear outline.
- 检查　大面积色块柔和，播放键与文字仍清晰。

### A038 想只用一个颜色也有层次 / 单色配色 / Monochromatic Color Scheme
围绕同一色相调整明度与饱和度。
- 中文　为阅读统计选一个蓝色主调，用浅蓝铺底、中蓝画进度、深蓝写数字，靠明暗区分信息层次。
- EN　Build reading statistics around a single blue hue. Use pale blue surfaces, mid-blue progress bars and dark blue figures.
- 检查　转成灰度后，背景、进度和主要数字仍能分清。

### A039 想让色彩自然地过渡 / 类似色配色 / Analogous Color Scheme
选取色环上相邻的色相，减少突兀的跳变。
- 中文　设计日落电台封面，让珊瑚红、暖橙和杏黄依次从天空过渡到地平线，文字置于深色前景。
- EN　Blend neighboring coral, orange and apricot hues from sky to horizon on the sunset radio cover. Place type over the dark foreground.
- 检查　天空色彩连贯，标题没有落在明暗交界处。

### A040 希望一个按钮特别突出 / 互补色配色 / Complementary Color Scheme
用色环上相对的两种色相拉开差异。
- 中文　用深蓝铺满跑步首页，只在开始跑步按钮使用鲜橙，按钮文字用深色，其余图标降低饱和度。
- EN　Use a deep blue running dashboard with vivid orange reserved for Start Run. Add dark button text and mute surrounding icons.
- 检查　第一眼落在橙色按钮，其他功能没有同等强度的亮色。

### A041 想有三种颜色，又怕太杂 / 分裂互补色 / Split-Complementary Color Scheme
主色搭配其互补色左右相邻的两种颜色。
- 中文　以蓝色作为旅行规划页主色，用黄橙标记收藏，用红橙突出临近出发的行程，搭配图标说明含义。
- EN　Anchor the trip planner in blue. Use yellow-orange for saved places and red-orange for upcoming departures, each with a distinct icon.
- 检查　三种颜色各有固定用途，辅色只占小面积。

### A042 白底看着太冷了 / 暖中性色 / Warm Neutrals
在白、灰、褐等中性色里加入轻微暖调。
- 中文　把陪伴日记背景改成暖白，分区用浅燕麦色，正文用深褐灰，保留用户照片原有色温。
- EN　Give the companion journal a warm white base, pale oat sections and deep brown-gray text. Keep photos true to their original color.
- 检查　背景略暖，照片和白色物体没有一同泛黄。

### A043 想像在森林小屋里 / 大地色系 / Earth Tones
从泥土、木材、苔藓等自然环境中提取配色。
- 中文　为自然音效库选用苔绿、栗褐与砂岩色，搭配米白标签和深色文字，让不同场景共享自然色调。
- EN　Unify the nature sound library with moss, chestnut and sandstone tones. Use ivory labels with dark lettering across scenes.
- 检查　切换雨林、溪流与木屋后，各页仍像同一套产品。

### A044 想轻柔、明亮、有点甜 / 粉彩色系 / Pastel Colors
用明度高、饱和度较低的颜色形成轻盈印象。
- 中文　给心情记录页铺浅杏、薄荷和淡紫色块，用深色文字标注情绪名称，选中项增加深色描边。
- EN　Use pastel peach, mint and lilac for the mood tracker. Add dark emotion labels and outline the selected mood.
- 检查　浅色面板之间有边界，能轻松读出情绪名。

### A045 每页都很花，想统一一下 / 强调色 / Accent Color
保留少量醒目颜色，专门提示重点或操作。
- 中文　统一任务应用的强调色，把青绿留给主操作和当前选中项，普通标签改用中性灰，错误提示单独处理。
- EN　Reserve teal for primary actions and current selections across the task app. Give regular tags a neutral gray and errors a separate treatment.
- 检查　同一屏只在少数关键位置出现青绿。

### A046 不同页面的状态颜色老在变 / 语义色 / Semantic Colors
按成功、警告、错误等固定含义分配颜色。
- 中文　为设备页和通知页统一状态色，绿色对勾表示在线，琥珀色时钟表示等待，红色配文字提示故障。
- EN　Apply the same status palette to devices and alerts. Pair green checks with online states, amber clocks with pending states and red labels with faults.
- 检查　同一状态跨页用色一致，去掉颜色也能认出状态。

### A047 夜里打开别晃眼 / 深色模式 / Dark Mode
重新分配深浅层级，适合暗环境浏览。
- 中文　为睡前播放器制作深色主题，底层用深蓝灰，控制面板略亮，弱化大面积白色封面并保留清晰进度。
- EN　Create a dark bedtime player with a deep blue-gray base and a slightly lighter control panel. Tone down bright cover art and keep progress clear.
- 检查　夜间切歌时没有突兀的白色闪屏，进度仍可辨。

### A048 封面照片来源太杂 / 双色调 / Duotone
把照片的暗部和亮部分别映射到两种颜色。
- 中文　把播客封面照片统一成双色调，暗部映射到深紫，亮部映射到淡桃色，保留面部层次与标题对比。
- EN　Unify podcast photos with a duotone treatment. Map shadows to deep violet and highlights to pale peach while retaining facial detail and title contrast.
- 检查　照片风格一致，人物五官没有糊成一个色块。

## 字体排印

### A049 每一页字都忽大忽小 / 字号层级 / Type Scale
建立标题、正文、注释等可重复使用的字号档位。
- 中文　给阅读应用设定四档字号，分别用于章标题、小节标题、正文和脚注，同级文字跨页使用同一档。
- EN　Define a four-step type scale for chapter titles, section headings, body copy and footnotes. Reuse each level across the reader.
- 检查　翻页后，同级标题和正文字号一致。

### A050 重点要突出，又不想放大 / 字重 / Font Weight
利用笔画粗细区分重点与普通信息。
- 中文　在消息列表中用半粗体显示未读会话名，常规字重显示已读会话，保持字号与头像尺寸统一。
- EN　Use semibold names for unread conversations and regular names for read ones. Keep text size and avatar dimensions consistent.
- 检查　切换已读状态时行高稳定，字重差异可见。

### A051 长文读着一行挤一行 / 行高 / Line Height
调整相邻两行文字基线之间的距离。
- 中文　给睡前故事正文增加行高，先按字号的 1.6 倍试排，逐行检查汉字、引号与拼音是否相碰。
- EN　Try a line height of about 1.6 times the text size for bedtime stories. Check Chinese characters, quotes and pinyin for collisions.
- 检查　连续阅读几段时容易找到下一行，标注没有重叠。

### A052 英文小标题挤成一团 / 字间距 / Tracking
统一加减一段文字里相邻字符的间隔。
- 中文　把音乐分类的全大写英文标签略微拉开字距，保留正文原有间距，检查较长的分类名是否换行。
- EN　Add slight tracking to uppercase music category labels. Leave body spacing intact and check longer category names for wrapping.
- 检查　大写字母容易逐个分辨，词与词的间隔更明显。

### A053 标题里两三个字母缝特别大 / 字偶距 / Kerning
单独修正特定字母对之间的空隙。
- 中文　优化启动页英文标志，单独调整 AV、To 等组合的字偶距，缩小到手机实际显示尺寸后检查。
- EN　Refine kerning in the launch wordmark, especially AV and To pairs. Review spacing at the size used on the phone.
- 检查　没有个别字母看似脱离单词或相互粘连。

### A054 平板上一行字太长了 / 行长 / Line Length
通过限制文本栏宽度减少眼睛横向移动。
- 中文　限制平板文章页正文的最大宽度，随字号调整每行容纳的字数，两侧多出的空间留给页边距。
- EN　Cap the text column width on tablet articles. Adapt the line length to the chosen text size and use extra space for margins.
- 检查　横屏阅读时，视线换行能轻松找到下一行开头。

### A055 倒计时数字一直左右跳 / 等宽数字 / Tabular Figures
每个数字占相同宽度，变化时周围内容保持稳定。
- 中文　为专注计时器启用等宽数字，固定分隔符与单位的位置，让秒数从十一变成十时其余数字保持不动。
- EN　Use tabular figures in the focus timer. Fix separator and unit positions so adjacent digits stay still as the seconds change from 11 to 10.
- 检查　对照 11、10、08 三个状态，冒号位置相同。

### A056 想让标题像一本纸质书 / 衬线体 / Serif Typeface
字形末端带修饰，适合营造印刷品的阅读氛围。
- 中文　为随笔应用选用有书卷气的宋体章标题，保留标题周围留白，工具栏使用清晰简洁的黑体。
- EN　Use a Song-style Chinese serif for essay titles, framed by generous space. Set toolbar labels in a clear sans serif.
- 检查　章标题带有清晰笔锋，工具栏小字仍然易读。

### A057 工具界面想干净利索 / 无衬线体 / Sans-Serif Typeface
笔画末端简洁，便于构建紧凑的操作界面。
- 中文　为设备控制页选用字形开阔的无衬线字体，检查型号中的数字零、字母 O 和大小写组合。
- EN　Choose an open sans serif for device controls. Check how the font distinguishes zeros, capital O and mixed-case model codes.
- 检查　用户可以准确抄写型号，无需放大辨认。

### A058 中英文排在一起高低不齐 / 中西文混排 / Mixed-Script Typesetting
协调不同文字系统的视觉大小、基线与间距。
- 中文　调整设备名称中的中英文混排，让英文型号与中文名视觉高度协调，数字和单位之间保留适当间距。
- EN　Balance Chinese device names with Latin model codes. Match their apparent sizes, check baselines and space numbers from units.
- 检查　同一行的英文型号不突兀上浮或下沉。

### A059 想让引用段落边缘整齐 / 悬挂标点 / Hanging Punctuation
让部分标点伸出文本边缘，使正文视觉对齐。
- 中文　排版每日摘录，将开引号悬挂在正文左侧边界之外，首个汉字与后续各行对齐，预留足够页边距。
- EN　Hang the opening quote outside the left edge of the daily excerpt. Align the first Chinese character with the lines below and allow room in the margin.
- 检查　引号完整可见，汉字左侧形成一条整齐直线。

### A060 标题换行后只剩一个字 / 标题均衡换行 / Balanced Text Wrapping
调整短标题的断行位置，使各行长度接近。
- 中文　为首页推荐文章的两行标题做均衡换行，尽量让完整词组留在同一行，在不同字号下重新排版。
- EN　Balance two-line feature headlines on the home screen. Keep phrases together where possible and reflow when the text size changes.
- 检查　常见屏宽下，末行很少只剩一个字或标点。

## 光影材质

### A061 想透出后面的风景 / 玻璃拟态 / Glassmorphism
用半透明面板、背景模糊与边缘亮线模拟玻璃。
- 中文　为夜景播放器设计一层磨砂玻璃控制面板，模糊面板下方的风景，用细亮边勾勒轮廓，文字保持实色。
- EN　Place frosted glass controls over the night landscape. Blur the scenery beneath the panel, add a fine rim highlight and keep text opaque.
- 检查　能感到景物色彩透出，按键与文字清晰。

### A062 想像从底板上浮出来 / 新拟物化 / Neumorphism
以同色表面和成对的明暗阴影表现软浮雕。
- 中文　在浅灰底板上做一枚同色音量旋钮，左上加柔和亮边，右下加暗影，用深色指针标明当前音量。
- EN　Sculpt a pale gray volume dial from a matching panel. Light the upper left, shade the lower right and mark the level with a dark pointer.
- 检查　旋钮看起来微凸，指针和轮廓在暗光下可辨。

### A063 浮层像贴在屏幕上 / 投影 / Drop Shadow
利用遮挡物投下的影子表达它与背景的距离。
- 中文　给地图上的地点预览卡添加向下偏移的柔和投影，缩小定位按钮的阴影，让两者的高度有区别。
- EN　Add a soft downward drop shadow to the map preview card and a tighter one to the location control to suggest two elevations.
- 检查　预览卡和地图有分离感，投影没有糊住地名。

### A064 选中的格子想有凹进去的感觉 / 内阴影 / Inner Shadow
在轮廓内侧塑造凹槽和压下去的触感。
- 中文　给音效键盘的按下状态加轻微内阴影，减弱外投影，同时点亮键面符号，松手后恢复原状。
- EN　Add a shallow inner shadow to pressed sound pads, reduce the outer shadow and brighten the symbol. Restore the default look on release.
- 检查　按下时键面显得下沉，松手后阴影恢复。

### A065 物件像飘着，想让它站稳 / 接触阴影 / Contact Shadow
在物体贴近承托面的位置形成窄而深的暗部。
- 中文　给陪伴角色的脚底加一层贴近地面的接触阴影，脚掌下方最深，向外快速变淡，抬脚时阴影变散。
- EN　Ground the companion with a contact shadow darkest beneath the feet. Fade it quickly outward and soften it as a foot lifts.
- 检查　站立时脚底贴地，抬脚和落地的阴影有区别。

### A066 想像阴天窗边那样柔和 / 漫射光 / Diffuse Lighting
让光线从较宽的方向照入，减弱刺眼亮斑。
- 中文　为阅读应用的立体书架插图加左侧大面积漫射光，保留书脊起伏，淡化边缘生硬的黑色阴影。
- EN　Light the reading app's illustrated bookshelf with broad diffuse light from the left. Preserve spine contours and soften harsh shadows.
- 检查　书脊层次可见，亮面没有大片纯白。

### A067 想让主角从深色背景里跳出来 / 轮廓光 / Rim Lighting
在主体外沿加一条受光亮边，帮助分离前后景。
- 中文　在深夜欢迎页给深色角色加一圈偏蓝的侧后方轮廓光，让耳尖和肩部亮起，脸部保留柔和细节。
- EN　Use cool blue rim light from behind the dark companion on the night welcome screen. Catch the ears and shoulders and keep facial detail soft.
- 检查　深色背景下耳尖可辨，亮边随造型变化。

### A068 背景渐变太像一条直线 / 网格渐变 / Mesh Gradient
利用多个可控色点形成柔和的局部色彩过渡。
- 中文　为心情首页设置雾紫、桃粉与浅蓝三个渐变色点，避开正文形成色彩交汇，在标题下方保留平缓浅色。
- EN　Blend lavender, peach and sky blue in a mesh gradient for the mood screen. Keep color intersections away from text and the title area pale.
- 检查　颜色在不同方向自然交叠，标题下方明暗稳定。

### A069 想有纸张那样细细的颗粒 / 颗粒纹理 / Grain Texture
叠加细微不规则颗粒，丰富平坦色面。
- 中文　给手帐封面的米色背景叠加低强度细颗粒，只覆盖插画与底色，日期、正文和图标保持清晰。
- EN　Add faint fine grain to the beige journal cover and its illustration. Keep dates, text and interface icons crisp.
- 检查　正常尺寸下纸感轻微可见，字符边缘没有噪点。

### A070 想像磨砂陶瓷一样安静 / 哑光表面 / Matte Finish
用宽而柔和的明暗过渡表现低光泽材质。
- 中文　将智能音箱配对页的设备插图做成哑光陶瓷质感，机身高光宽而淡，边角保留柔和体积变化。
- EN　Give the speaker illustration a matte ceramic finish on the pairing screen. Use broad faint highlights and soft shading around the edges.
- 检查　外壳体积清楚，看不到镜面般的环境倒影。

### A071 想让徽章有珍珠母贝的变色感 / 虹彩 / Iridescence
让表面颜色随观察角度变化，产生贝壳般的光泽。
- 中文　为周年数字徽章设计局部虹彩，轻转徽章时边缘从青绿过渡到淡紫，中间的年份保持稳定深色。
- EN　Add iridescence to the anniversary badge rim. Shift from teal to lavender as it tilts and keep the year in a steady dark tone.
- 检查　转动时边缘色彩变化连贯，年份始终易读。

### A072 想让灯像真的在发光 / 辉光 / Bloom
让亮部的光晕少量扩散到周围区域。
- 中文　在夜间小屋插图里为亮起的窗户加暖色辉光，让光晕只轻微越过窗框，保留窗格与周围树枝细节。
- EN　Add a restrained warm bloom to lit cabin windows in the night scene. Let light spill just beyond each frame and preserve panes and branches.
- 检查　窗户有发光感，窗格线条和相邻文字仍清楚。

## 图标与插画

### A073 一排图标看着像东拼西凑 / 图标基准线 / Icon Keylines
用统一参考框控制圆形、方形和长条图标的比例。
- 中文　为底栏图标建一套圆形、方形与竖向矩形基准线，让时钟、日历和书签共用同一画布与中心。
- EN　Build circular, square and vertical keylines for the bottom bar. Draw clock, calendar and bookmark icons on the same centered canvas.
- 检查　三个图标在同一排时没有明显偏高或偏低。

### A074 明明一样大，圆图标却显小 / 视觉尺寸校正 / Optical Sizing
按人眼感到的大小微调图形的实际尺寸。
- 中文　把播放器中的圆形、三角形和方形图标并排预览，略放大视觉偏小的图形，按钮触控范围保持一致。
- EN　Preview circle, triangle and square player icons side by side. Enlarge shapes that look smaller while keeping touch areas equal.
- 检查　三个按钮在手机上看起来分量相近。

### A075 线条有粗有细，显得不统一 / 描边粗细 / Stroke Weight
控制线性图标中笔画的可见厚度。
- 中文　统一设备列表的线性图标描边，让耳机、音箱和手表在相同显示尺寸下线条等粗，检查细小转角。
- EN　Match the stroke weight of headphone, speaker and watch icons at their final display size. Inspect small corners for buildup.
- 检查　图标并列时线条粗细相近，转角没有黑疙瘩。

### A076 想让图标圆润亲和一些 / 圆形端点与连接 / Round Caps and Joins
把开放线条的末端与折角处理成圆弧。
- 中文　给陪伴应用的返回箭头、加号和对话框图标统一圆形端点与圆角连接，保留清楚的箭头方向。
- EN　Use round caps and joins for the companion app's back arrow, plus and chat icons. Keep the arrow direction unmistakable.
- 检查　开放笔画的端点一致，箭头仍有明确指向。

### A077 想缩得很小也一眼认出来 / 剪影 / Silhouette
用外轮廓传达物体的关键特征。
- 中文　设计一枚小镇入口图标，以屋顶、烟囱和拱门构成简洁剪影，删去瓦片与窗帘等微小细节。
- EN　Shape the town entrance icon around a roof, chimney and archway. Simplify the silhouette by dropping tiny tile and curtain details.
- 检查　图标缩小并填成纯黑后，仍能看出是房屋。

### A078 想把两个意思藏进一个图标 / 负形 / Negative Space
利用轮廓内部或形状之间的空白表达第二层含义。
- 中文　为助眠电台绘制月亮形标志，在月牙内部用负形切出小型播放三角，保留清晰连续的月牙外缘。
- EN　Draw a crescent mark for sleep radio. Cut a play triangle into the negative space inside the crescent and keep its outer edge intact.
- 检查　单色小图下能辨认月亮和播放符号。

### A079 选中哪个图标老是看不出来 / 线框与填充图标 / Outlined and Filled Icons
用同一图形的空心和实心版本区分状态。
- 中文　给收藏按钮画一对轮廓相同的星形图标，未收藏时用线框，已收藏时填实，切换时保持中心不动。
- EN　Draw matching star icons for Favorites. Use an outline when inactive and a solid fill when saved. Keep the center fixed on toggle.
- 检查　黑白截图中也能分辨收藏状态，图标不会跳位。

### A080 想像一个可以俯看的微缩房间 / 等距插画 / Isometric Illustration
沿固定轴向描绘立体物体，平行线保持平行。
- 中文　为设备管理页绘制等距卧室插画，让床、窗与床头音箱沿同一组等距轴线排列，设备热点贴近实物。
- EN　Draw an isometric bedroom for device management. Align the bed, window and speaker to the same axes and place hotspots beside each device.
- 检查　同方向家具边线互相平行，设备标记不遮挡主体。

### A081 想添点趣味，又怕插图喧宾夺主 / 点缀插画 / Spot Illustration
用小幅独立插画辅助一条具体信息。
- 中文　为清空待办后的提示画一只收好笔记本的小鸟，插图置于完成文案上方，留出添加任务入口。
- EN　Add a small spot illustration of a bird closing a notebook above the all-done message. Leave the Add Task action visible.
- 检查　插图表达完成感，按钮无需滚动即可看到。

### A082 想像亲手画给我的 / 手绘插画 / Hand-Drawn Illustration
保留自然笔触和轻微不规则的线条变化。
- 中文　给每日日记的天气角标画一组铅笔手绘小图，用略有起伏的云朵轮廓和稀疏排线表现阴晴。
- EN　Draw pencil weather vignettes for the daily journal. Use slightly irregular cloud outlines and sparse hatching to distinguish sunny and overcast days.
- 检查　天气差异一眼能认出，各图的笔触像出自同一支笔。

### A083 想像一层层剪出来的纸景 / 剪纸插画 / Paper-Cut Illustration
用分层色纸轮廓和窄阴影模拟纸张叠放。
- 中文　为森林音景封面设计三层剪纸，前景草叶、中景树屋、远景山脊逐层变浅，纸层之间加细窄投影。
- EN　Build a paper-cut forest cover with foreground grass, a midground treehouse and pale distant ridges. Separate paper layers with narrow shadows.
- 检查　远中近景层次清楚，纸层边缘有轻微厚度。

### A084 想像软陶捏的小玩具 / 黏土风格三维插画 / 3D Clay Illustration
用圆润体块、柔和光照和低光泽表面模拟软陶。
- 中文　为新用户引导页塑造软陶小闹钟，用圆润短脚、厚实指针和柔和侧光，保留少量手工压痕。
- EN　Model a clay alarm clock for onboarding. Give it stubby rounded feet, chunky hands, soft side lighting and a few subtle thumbprints.
- 检查　小尺寸下能认出闹钟，表面手工痕迹不过分密集。

## 组件设计

### A085 按钮都在抢注意力 / 按钮层级 / Button Hierarchy
用不同的视觉分量区分主次操作。
- 中文　给睡前首页做一颗实心的「开始助眠」主按钮，定时用描边按钮，查看历史用文字链接。
- EN　On the bedtime screen, use a filled button for Start, an outlined button for Timer, and a text link for History.
- 检查　眯眼看时最突出的是「开始助眠」。

### A086 点下去像没反应 / 按钮状态 / Button States
用外观变化说明按钮此刻能做什么。
- 中文　画出语音发送键的默认、按下、发送中和失败四态，发送中锁定重复点击，失败时允许重试。
- EN　Show the voice message button at rest, pressed, sending, and failed. Block duplicate sends and offer a retry on failure.
- 检查　连点只发送一次，失败后能再次操作。

### A087 几个时间范围切换太麻烦 / 分段控件 / Segmented Control
几个互斥选项共用一排，当前选择始终可见。
- 中文　在睡眠趋势图上方放「日、周、月」分段控件，用实心底块标出选中项，切换时保留图表位置。
- EN　Add a Day, Week, Month control above the sleep chart. Fill the selected segment and keep the chart in place as the range changes.
- 检查　始终只有一项选中，图表位置稳定。

### A088 筛选条件选完就忘了 / 筛选标签 / Filter Chips
把已选条件做成可点选的小标签。
- 中文　在声音库顶部排放「雨声」「无旋律」等筛选标签，选中后加勾，提供清空全部条件的入口。
- EN　Place filter chips such as Rain and No Melody above the sound library. Check active filters and include a Clear All action.
- 检查　能看出全部生效条件并单独取消。

### A089 开关到底开没开 / 切换开关 / Toggle Switch
拨动后立即改变一个二选一设置。
- 中文　把「睡前提醒」做成即时生效的开关，用滑块位置和开关文字共同指示状态，开启后展示提醒时间。
- EN　Make bedtime reminders an instant toggle. Show On or Off beside the switch and reveal the reminder time when enabled.
- 检查　转成灰度后仍能区分开启和关闭。

### A090 音量很难微调 / 连续滑块 / Continuous Slider
沿轨道拖动，在一段范围内连续调值。
- 中文　为白噪声混音器画独立音量滑块，拖动时显示百分比，轨道两端提供可逐步调节的减号和加号。
- EN　Give each sound its own volume slider. Show the percentage while dragging and add minus and plus controls for fine adjustments.
- 检查　可拖动粗调，也能点按微调。

### A091 设置次数总得敲键盘 / 步进器 / Stepper
每点一次就按固定幅度增减数值。
- 中文　用减号、数值和加号设置专注轮数，每次增减一轮，到达最小值时禁用减号并保留当前数值。
- EN　Set focus rounds with a minus button, a count, and a plus button. Change one round per tap and disable minus at the minimum.
- 检查　每次只变一轮，最小值处无法再减少。

### A092 选时间要填好多格 / 时间选择器 / Time Picker
把时刻拆成容易调整的小时和分钟。
- 中文　为起床提醒设计滚轮式时间选择器，突出居中选中的时和分，按系统时制显示，并预览下次响铃日期。
- EN　Use hour and minute wheels for wake-up time. Highlight the center row, follow the device clock format, and preview the next alarm date.
- 检查　跨过午夜时预览日期随之更新。

### A093 调个小设置还得跳页 / 底部面板 / Bottom Sheet
从底边展开一块面板，背后保留当前内容。
- 中文　在播放页底部弹出定时面板，列出常用时长和自定义入口，露出背后的曲名，提供明确的关闭键。
- EN　Open a sleep timer sheet over the player with preset durations, a custom option, and a close button. Keep the track title visible.
- 检查　关闭后仍停留在原曲的播放页。

### A094 保存成功老要我点确定 / 轻量提示条 / Snackbar
用短暂提示反馈操作结果，不打断当前任务。
- 中文　收藏声音后在底部播放条上方显示「已收藏」和「撤销」，无需确认即可继续浏览，提示稍后自行消失。
- EN　On saving a sound, show a Saved message with Undo above the mini player. Let browsing continue and dismiss the message automatically.
- 检查　提示不挡播放键，点击撤销可还原。

### A095 下载到哪儿了没个数 / 确定型进度条 / Determinate Progress Bar
已知总量时，用填充比例显示完成程度。
- 中文　给离线音频包显示按实际字节数增长的进度条，旁边标出已下载量和总量，暂停时保留原进度。
- EN　Show download progress from actual bytes transferred. Label the downloaded and total sizes, and hold the bar in place while paused.
- 检查　暂停时数值与条长保持一致。

### A096 初次加载一片空白 / 骨架屏 / Skeleton Screen
先显示内容的占位轮廓，提前交代页面结构。
- 中文　为日记列表设计静态骨架屏，按真实封面和两行摘要预留位置，内容加载后原位替换，失败时切换为重试入口。
- EN　Reserve space for each journal cover and two summary lines with static placeholders. Replace them in place or show Retry if loading fails.
- 检查　首屏内容到位时列表没有明显跳动。

## 导航与交互

### A097 常用功能藏得太深 / 底部导航 / Bottom Navigation
把常用的一级入口放在屏幕下方。
- 中文　把「今日、声音、记录、我的」设为底部固定入口，图标配文字，当前页用实心图标和短横线标明。
- EN　Use a bottom bar for Today, Sounds, Log, and Profile. Pair icons with labels and mark the current tab with a filled icon and a short line.
- 检查　四个一级页面之间均可一次点按切换。

### A098 层层点进去就迷路 / 层级导航 / Hierarchical Navigation
从总览逐级进入详情，返回时沿原路退出。
- 中文　把项目区分成项目列表、任务列表和任务详情三级，页头标出当前位置，让返回键每次退回上一级。
- EN　Organize projects into project list, task list, and task detail. Title each screen clearly and make Back return one level at a time.
- 检查　从任务详情返回两次可回到项目列表。

### A099 新手一进来就被设置吓退 / 渐进式披露 / Progressive Disclosure
先展示常用选项，按需展开复杂设置。
- 中文　创建专注计时器时先展示时长与开始键，把循环、休息和自动续开收进「更多设置」，展开后允许直接调整。
- EN　Show duration and Start first. Put repeat, break length, and auto-start under More Settings and let users edit them in place.
- 检查　默认界面可直接开始，展开后能编辑高级选项。

### A100 想直接拖动安排日程 / 直接操纵 / Direct Manipulation
用手移动屏幕上的对象来完成操作。
- 中文　让日程块长按后可沿时间轴拖动，实时预览起止时间，松手后保存新时段，另提供点按编辑入口。
- EN　Let users hold and drag an event along the timeline. Preview its new times, save on release, and offer tap-to-edit as an alternative.
- 检查　预览时间与松手后的保存时间一致。

### A101 常用操作挤满一行 / 滑动操作 / Swipe Actions
侧滑某一项即可露出相关操作。
- 中文　在任务列表里左滑一行露出「稍后」和「归档」，点按才执行，同样的操作也放进该行的更多菜单。
- EN　Swipe left on a task to reveal Snooze and Archive. Require a tap to execute either action and include both in the overflow menu.
- 检查　只滑动不会改数据，两种入口都可用。

### A102 想一次整理很多条 / 多选模式 / Multi-select Mode
选中多项后统一处理。
- 中文　给收藏夹增加「选择」入口，进入后显示每行勾选框和已选数量，底栏只保留移动与取消收藏。
- EN　Add Select to Favorites. Show row checkboxes and a live count in selection mode, with Move and Remove from Favorites in the bottom bar.
- 检查　勾选数量和实际处理的条目数相同。

### A103 设置太多找不到 / 即时搜索 / Search as You Type
边输入边缩小结果范围。
- 中文　给设置页加即时搜索，输入「提醒」就列出相关选项及所属分组，点击结果可直达对应设置并短暂标记。
- EN　Filter settings as the user types. Show each matching reminder setting with its group, then open and briefly highlight it on tap.
- 检查　输入部分关键词即可定位到具体开关。

### A104 切回去又要重头翻 / 状态恢复 / State Restoration
回到页面时接着之前的位置和选择。
- 中文　从声音库进入播放器再返回时，恢复原搜索词、筛选条件和滚动位置，让刚才播放的曲目仍在视野中。
- EN　When returning from the player, restore the query, filters, and scroll position so the track just played stays in view.
- 检查　切换前后的可见曲目和筛选条件一致。

### A105 点提醒却只进了首页 / 深层链接 / Deep Linking
从通知或链接直接打开相关内容。
- 中文　点击日记提醒后打开当天的编辑页，已有草稿时继续编辑，目标失效时提供返回日记列表的入口。
- EN　Open today's journal editor from a reminder. Resume any existing draft and offer the journal list if the entry is unavailable.
- 检查　从关闭状态点通知也能打开指定日记。

### A106 不知道数据是不是最新的 / 下拉刷新 / Pull to Refresh
从列表顶端向下拉，主动更新内容。
- 中文　为设备记录页设计下拉刷新，越过触发点时提示松手，更新后显示同步时间，失败时保留已有记录。
- EN　Add pull to refresh to the device log. Signal when to release, show the last sync time on success, and keep existing records on failure.
- 检查　短拉不触发，断网刷新不清空记录。

### A107 想边听边逛而且随时能停 / 迷你播放器 / Mini Player
离开播放页后保留简洁的播放控制。
- 中文　把完整播放器收起为底栏上方的迷你播放条，显示曲名与暂停键，点曲名可展开，切页时保持播放。
- EN　Collapse the player into a mini bar above navigation. Show the track title and Pause, expand on title tap, and keep audio playing across tabs.
- 检查　切换栏目时音乐不断，暂停键始终可用。

### A108 怕点错了没法恢复 / 撤销操作 / Undo
允许用户反悔并恢复刚才的内容。
- 中文　任务归档后提供撤销入口，恢复时保留原标签和排序位置，提示消失后仍能从归档列表找回。
- EN　Offer Undo after archiving a task. Restore its tags and list position, and keep it recoverable from the archive after the prompt disappears.
- 检查　撤销后任务回到原位置且标签未丢失。

## 动态效果

### A109 动起来太机械了 / 弹簧动画 / Spring Animation
让元素带一点惯性，接近终点时自然回稳。
- 中文　让陪伴角色被轻点后略微下沉再回弹，调高阻尼，只留一次很小的回摆，头顶文字保持静止。
- EN　Let the companion dip on tap and spring back with high damping and one subtle overshoot. Keep the label above it still.
- 检查　角色回到原位后不再来回抖动。

### A110 弹窗出现得太生硬 / 减速缓动 / Ease-out
物体先快速移动，快到目标时逐渐减速。
- 中文　让音乐队列从屏幕下沿滑入，起步快、接近停靠位置时减速，停稳后保持列表首行与面板边缘的间距。
- EN　Slide the play queue up from the bottom with an ease-out curve. Decelerate into place and keep the first row at a fixed inset.
- 检查　逐帧看越接近终点位移越小，无回弹。

### A111 进详情页像突然换了个应用 / 共享元素转场 / Shared Element Transition
让两页的同一元素连续移动，保留视觉线索。
- 中文　从专辑列表进入详情时，让被点中的封面从原位置放大到页首，返回时沿原路径缩回对应列表项。
- EN　Animate the tapped album cover from its list position to the detail header. Reverse the transition to the same item on return.
- 检查　来回切换时始终能跟踪同一张封面。

### A112 切换背景像闪了一下 / 交叉淡化 / Crossfade
上一画面渐隐时，下一画面同时渐显。
- 中文　切换雨夜与晨雾主题时让两幅背景交叉淡化，先备好新图再过渡，播放键和进度条保持原位。
- EN　Crossfade between the rainy night and morning mist backgrounds once the next image is ready. Keep playback controls and progress fixed.
- 检查　中途没有空白帧，控件没有跟着淡出。

### A113 整页同时冒出来太乱 / 错峰动画 / Staggered Animation
让同组元素依次出现，形成阅读顺序。
- 中文　在每周回顾首屏让总时长、趋势图和建议依次淡入，间隔短且彼此重叠，返回页面时直接展示结果。
- EN　Fade in weekly totals, the trend chart, and the suggestion in that order with short overlaps. Show all three immediately on return.
- 检查　三项按顺序出现，返回时无需重看动画。

### A114 想让陪伴角色像在呼吸 / 待机动画 / Idle Animation
没有输入时，让角色以微小循环动作保持活力。
- 中文　在等待语音输入时，让猫头鹰胸前的羽毛缓慢起伏，偶尔眨眼，脚部固定，开始聆听时切换为专注姿态。
- EN　While waiting for voice input, animate a subtle rise and fall in the owl's chest and occasional blinks. Keep its feet planted and switch to an attentive pose when listening.
- 检查　循环衔接自然，开始聆听后待机动作结束。

### A115 想让风景有前后层次 / 视差滚动 / Parallax Scrolling
近景和远景以不同速度移动，产生纵深感。
- 中文　滚动声音场景页时，让近处竹叶跟随页面移动，远山移动更慢，标题和播放控件保持正常滚动速度。
- EN　Move foreground bamboo with the soundscape page and distant hills more slowly. Keep the title and player controls at normal scroll speed.
- 检查　远山位移小于竹叶，标题和按钮没有漂移。

### A116 点收藏想有点小惊喜 / 微交互 / Microinteraction
用短小的反馈确认一个具体动作。
- 中文　点收藏时让星标从空心填满，轻轻放大后回到原尺寸，再次点按时恢复空心，避免遮挡旁边的曲名。
- EN　Fill the favorite star on tap, briefly scale it up, then return it to size. A second tap clears the fill without obscuring the track title.
- 检查　连续点击后星标和实际收藏状态一致。

### A117 播放键切换像换了张贴纸 / 形态变换 / Shape Morphing
让一个轮廓连续变成另一个轮廓。
- 中文　把播放三角形沿中间分成两块，启动时平滑变成两条暂停竖线，切换过程中保持图形中心和触控范围稳定。
- EN　Split the play triangle into two shapes and morph them into pause bars on playback. Preserve the icon center and touch area throughout.
- 检查　慢放能看出轮廓连续变化，按钮中心不动。

### A118 拖动时画面总跟不上手 / 手势驱动动画 / Gesture-driven Animation
让画面进度直接跟随手指位置。
- 中文　下拉收起播放页时，让封面大小和面板位置跟随拖动距离，松手后根据速度与距离决定收起或复位。
- EN　Link album art size and panel position to the downward drag. On release, use travel distance and velocity to collapse or restore the player.
- 检查　手指停住时画面也停住，反向拖动能跟回。

### A119 快速连点时动画会打架 / 可中断动画 / Interruptible Animation
新操作可随时接管未结束的过渡。
- 中文　给任务详情的展开与折叠做可中断动画，用户中途反向点按时，从当前高度平滑反转并响应最后一次操作。
- EN　Make task expansion interruptible. Reverse smoothly from the current height on a second tap and honor the most recent action.
- 检查　快速反复点按不跳帧回起点，最终状态正确。

### A120 想看出记录去了哪里 / 路径动画 / Motion Path Animation
用一条连续轨迹说明对象从哪里到哪里。
- 中文　把日记加入合集时，让缩略图沿短弧线移动到合集入口并缩小，原文保持可读，到达后更新合集数量。
- EN　When adding a journal entry to a collection, shrink a thumbnail along a short arc toward the collection button. Keep the entry readable and update the count on arrival.
- 检查　动线终点对准合集入口，计数只增加一次。

## 体验与无障碍

### A121 第一次打开不知道干什么 / 空状态 / Empty State
还没有内容时，解释原因并给出下一步。
- 中文　为没有记录的睡眠日历画一幅小月亮插画，写「还没有睡眠记录」，下方给出「添加第一条记录」按钮。
- EN　Show a small moon illustration on an empty sleep calendar, explain that no nights are logged yet, and offer an Add First Entry button.
- 检查　添加第一条记录后空状态立即消失。

### A122 填完才知道哪里错了 / 行内校验 / Inline Validation
在出错字段附近指出问题和具体改法。
- 中文　用户离开专注时长输入框时检查数值，若填了零，在原框下方提示「请输入大于零的分钟数」，保留输入。
- EN　Validate focus duration when the field loses focus. For zero, show “Enter a duration greater than zero minutes” below the field and preserve the input.
- 检查　错误紧邻输入框，改为有效值后提示解除。

### A123 没网时不敢继续写 / 离线优先设计 / Offline-first Design
先在设备上保存，联网后再同步。
- 中文　为心情日记区分「已存本机」「同步中」「已同步」三态，离线仍可编辑，恢复网络后自动重试上传。
- EN　Show Saved on Device, Syncing, and Synced states for mood notes. Keep editing available offline and retry uploads when the connection returns.
- 检查　断网保存再重开仍有原文，联网后状态更新。

### A124 教程太长根本记不住 / 情境引导 / Contextual Onboarding
首次用到某项功能时才介绍它。
- 中文　用户第一次打开混音器时，用一条可关闭的提示指向音量滑块，让用户直接试调，操作完成后不再重复展示。
- EN　On the first mixer visit, point a dismissible tip at a volume slider and let the user try it immediately. Retire the tip after use.
- 检查　跳过引导也可混音，再次打开不会反复打断。

### A125 刚打开就要一堆权限 / 按需请求权限 / Just-in-Time Permission Requests
需要使用某项能力时才解释并请求权限。
- 中文　等用户点「录语音日记」时再说明麦克风用途并请求权限，若被拒绝，保留文字记录入口和已有草稿。
- EN　Explain and request microphone access when Record Voice Note is tapped. If declined, preserve the draft and offer text entry.
- 检查　普通浏览不触发权限框，拒绝后仍能写日记。

### A126 小图标老是点不中 / 触控目标 / Touch Target
真正能点中的范围可以比图标更大。
- 中文　扩大床头播放器暂停和定时图标周围的可点击区域，保持图形尺寸不变，给相邻操作预留互不重叠的间隙。
- EN　Expand the hit areas around Pause and Timer on the bedside player. Keep the glyphs small and separate adjacent targets with a gap.
- 检查　点图标附近空白也能命中，两个热区不重叠。

### A127 读屏只说这是个按钮 / 无障碍名称 / Accessible Name
给控件补上能被读屏软件识别的名称。
- 中文　为纯图标播放键设置无障碍名称，暂停时读作「播放雨声」，正在播放时改为「暂停雨声」，同步更新图标。
- EN　Name the icon button Play Rain while paused and Pause Rain during playback. Update its accessible name and icon together.
- 检查　开读屏后能听到下一步操作和声音名称。

### A128 弹窗开了还在读背后内容 / 焦点管理 / Focus Management
控制读屏或键盘当前操作的对象。
- 中文　打开删除确认框时把焦点移到对话框标题，焦点只在框内移动，取消后回到发起操作的删除按钮。
- EN　Move focus to the confirmation title when the delete dialog opens. Keep focus inside and return it to Delete on cancellation.
- 检查　打开弹窗后无法聚焦背景，取消后回到原处。

### A129 趋势图用耳朵听不明白 / 图表文本替代 / Chart Text Alternative
用文字表达图表的主要信息并提供详细数据。
- 中文　给每周专注折线图配一句从真实数据生成的趋势摘要，注明单位，另提供按日期逐项查看数值的入口。
- EN　Add a data-driven trend summary with units to the weekly focus chart. Offer a dated list of values for a detailed review.
- 检查　不看曲线也能说出总体变化并查到每天数值。

### A130 红色绿色分不出来 / 非颜色提示 / Non-color Cues
用形状、符号或文字补充颜色表达的含义。
- 中文　在习惯打卡日历中用对勾表示完成、空圆表示未完成、短横表示休息，配文字图例并保留原有配色。
- EN　Mark completed days with a check, missed days with an empty circle, and rest days with a dash. Keep the colors and add a labeled legend.
- 检查　转成灰度后依然能区分三种状态。

### A131 不开声音也想跟上练习 / 同步字幕 / Synchronized Captions
让语音与有意义的声音都有对应的定时文字。
- 中文　为放松练习提供可开关的同步字幕，按节奏显示引导语，用「铃声」标记换段提示，字幕避开播放控件。
- EN　Add optional synchronized captions to relaxation sessions. Time each instruction to the audio, label the transition chime, and keep controls clear.
- 检查　静音观看也能按时跟随指令和换段提示。

### A132 动画看久了有点晕 / 减弱动态效果 / Reduced Motion
为不适应大幅运动的人提供平稳的等效反馈。
- 中文　响应系统的减弱动态效果设置，关闭风景视差和大幅缩放，用短淡化或直接切换呈现页面，保留操作结果提示。
- EN　Respect the system's reduced motion preference. Replace parallax and large zooms with brief fades or instant changes while retaining action feedback.
- 检查　开启后没有大幅位移，用户仍知道操作成功与否。
