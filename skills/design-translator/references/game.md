# 游戏设计词库

按需搜索。例句里的产品和数值只供参考。每条依次列出意图、术语、解释、中英文示例和检查方法。

## 风格组合

### G001 高级、克制 / 明度分组＋焦点控制 / Value grouping + focal control
把杂乱细节归成大块明暗，让注意力停在关键处。
- 中文　为小镇画廊设计一张可玩场景图。把墙面、地板和展柜压成三组明度，最强的明暗对比留给可修复的画作。门口只用一条窄光指路。
- EN　Design a playable town gallery in three value groups for walls, floor and cases. Reserve the strongest contrast for the painting players can restore. Guide them to the door with a narrow strip of light.
- 检查　转成灰度缩略图，先看到画作，再看到出口。

### G002 温暖、治愈 / 冷暖对比＋环境叙事 / Warm–cool contrast + environmental storytelling
用光和物件暗示有人在等你回家。
- 中文　设计猫头鹰小镇雨后的竹林小屋。室外保留灰蓝天光，室内透出蜂蜜色灯光。门廊放一双湿鞋，窗边的茶冒着细汽，入口保持畅通。
- EN　Design a bamboo cottage in Owl Town after rain. Contrast blue-gray daylight with honey-colored window light. Place wet shoes on the porch and steaming tea by the window. Keep the entrance clear.
- 检查　关掉任务文字，仍能判断哪间屋有人、从哪里进入。

### G003 未来、有科技感 / 场景内界面＋功能照明 / Diegetic UI + functional lighting
让场景本身显示信息，减少悬浮面板。
- 中文　为温室探索游戏设计灌溉谜题。玩家打开阀门时，水管沿流向逐段亮起，水箱液位同步上升，堵塞处显示断续纹路。
- EN　Build an irrigation puzzle in a futuristic greenhouse. As a valve opens, light pipe segments in flow order and raise the tank level. Mark a blockage with a broken line pattern.
- 检查　隐藏屏幕提示后，仍能沿水管找到堵塞的位置。

### G004 灵动、有生命力 / 日程系统＋情境反应 / NPC schedules + contextual reactions
居民平时有自己的事，遇到变化还会调整行动。
- 中文　为猫头鹰小镇的面包师设计一日活动。上午烤面包，下午去广场摆摊。下雨时移到骑楼下，雨停后接着卖剩下的面包，玩家离开也保留进度。
- EN　Give Owl Town’s baker a daily routine. Bake in the morning and sell in the square in the afternoon. Move under the arcade during rain, resume with remaining stock and preserve progress while the player is away.
- 检查　下雨后离开再回镇，检查摊位、存货和时间是否相互吻合。

### G005 复古、怀旧 / 限色像素画＋逐帧动画 / Limited-palette pixel art + frame-by-frame animation
用有限颜色和清楚的关键姿态唤起老游戏的感觉。
- 中文　设计海边邮局的像素场景。让屋顶、邮箱和邮差共用一组红色，按统一像素尺寸绘制，用四帧表现投信动作，信件落入后邮箱旗抬起。
- EN　Draw a seaside post office in pixel art. Share one family of reds across the roof, mailbox and courier. Keep pixel size consistent and animate mailing in four frames, raising the flag after delivery.
- 检查　按整数倍放大，像素边缘清晰，能指出信件离手和旗子升起的帧。

### G006 自然、松弛 / 有机路径＋疏密节奏 / Organic pathing + density variation
让探索路线在开阔和收拢之间自然变化。
- 中文　设计从风车草甸到音乐林地的散步路线。用缓弯小径穿过矮草，在入口收拢树冠，转弯后露出一片开阔水面，让玩家有地方停下听风。
- EN　Design a walk from a windmill meadow to a musical grove. Curve the path through low grass, close the canopy at the entrance and reveal open water after the bend, with room to pause and hear the wind.
- 检查　沿玩家视角走一遍，转弯前有去向线索，停下时能看见水岸。

### G007 梦幻、空灵 / 大气透视＋粒子特效 / Atmospheric perspective + particle effects
远景逐层变淡，少量光点提示近处空间。
- 中文　为夜间漂浮花园安排三层岛屿。近岛保留清晰踏脚石，中景加薄雾，远岛融入天色。只在可采集花朵附近放上升的微光粒子。
- EN　Stage a floating night garden in three layers. Keep nearby stepping stones crisp, add mist in the middle distance and blend distant islands into the sky. Reserve rising motes for collectible flowers.
- 检查　玩家能辨认下一块踏脚石，远景光点不会被误认成可采集物。

### G008 精密、专业 / 模块化建造＋吸附预览 / Modular building + snap preview
让玩家在落下零件前就知道是否对齐。
- 中文　为模型铁路游戏设计铺轨手感。拖动轨道时显示半透明预览，靠近接头自动对齐，方向不合时显示缺口和旋转提示，松手后允许撤销。
- EN　Design track placement for a model railway game. Show a ghost piece during dragging, snap it near a connector and mark gaps with a rotation hint when misaligned. Allow undo after placement.
- 检查　检查直轨、弯轨和错向接头三种情况，预览与落地结果一致。

### G009 可爱、不幼稚 / 剪影识别＋夸张姿态 / Silhouette readability + exaggerated poses
靠轮廓和动作塑造角色个性。
- 中文　为小镇猫头鹰画等比例的三张动作关键帧。用收翅低头表现害羞，身体前倾表现好奇，抬胸展翅表现得意。固定头身比和眼睛大小。
- EN　Draw three key poses of a town owl at the same scale. Fold the wings and bow for shyness, lean forward for curiosity and lift the chest with open wings for pride. Keep head proportions and eye size consistent.
- 检查　把角色涂成纯黑，三种情绪仍能通过姿态分辨。

### G010 安静、沉浸 / 稳定跟随镜头＋空间音频 / Steady follow camera + spatial audio
让画面留出观察时间，声音给出探索方向。
- 中文　设计黄昏竹林的漫游体验。镜头平稳跟随，停步时缓慢收住。溪水声固定在河床方向，竹叶声随树冠远近变化，音乐在玩家停步后淡出。
- EN　Create a dusk bamboo walk with a steady camera that settles gently at rest. Anchor stream sounds to the riverbed, vary leaf rustle by canopy distance and fade the music as the player stops.
- 检查　原地转身后，溪水声仍指向同一条河，镜头停稳后无反复摆动。

### G011 鲜明、大胆 / 平涂色块＋动作拖尾 / Flat shading + motion trails
用纯色轮廓和短暂轨迹突出高速动作。
- 中文　设计滑板送信小游戏。街区用蓝紫色块平涂，邮差穿明黄色外套。加速转弯时留一道短拖尾，在接近送信点前消散，给门牌留出视线。
- EN　Design a skateboarding delivery game with flat blue-violet streets and a bright yellow courier. Add a short trail during fast turns and fade it before delivery so house numbers stay visible.
- 检查　回放最快转弯片段时，角色、路口和门牌都能辨认。

### G012 手作、有故事 / 微缩场景＋持久状态 / Diorama aesthetic + persistent state
让玩家留下的痕迹成为小镇独有的细节。
- 中文　把作家房间做成剖开的微缩模型。书桌上保留折纸和没喝完的茶。玩家修好旧台灯后，灯罩保留缝补痕迹，下次进屋仍能开灯。
- EN　Build the writer’s room as a cutaway diorama with folded paper and unfinished tea. After the player fixes the old lamp, keep the stitched shade visible and the light usable on the next visit.
- 检查　存档再进房间，灯罩补丁与开关功能都保留，视角能看清桌面。

## 美术风格

### G013 小镇像摆在桌上的精致模型 / 微缩景观 / Diorama
把一小片世界当成独立的立体模型来构图。
- 中文　把风车草甸做成微缩景观，露出土层断面，用木栅栏收住边缘，保留风车到小屋的完整小径。
- EN　Build a meadow diorama with exposed soil edges, a low fence and a continuous path from the windmill to the cottage.
- 检查　缩小画面后仍能一眼看清风车、小屋和连接路线。

### G014 想要手作玩具的温度 / 黏土风格 / Claymation Aesthetic
圆润的形体和细微手捏痕迹让物件像黏土偶。
- 中文　让面包店的烤炉、面团和小动物都像手捏黏土，压低反光，仅在近景保留轻微指纹。
- EN　Give the bakery oven, dough and animals a hand-shaped clay look with soft highlights and faint fingerprints only in close-up.
- 检查　远看轮廓圆润，近看能辨出手作痕迹，表面不油亮。

### G015 想像翻开一本童话书 / 绘本风格 / Storybook Illustration
用简练轮廓、成组色块和手绘纹理讲述场景。
- 中文　将森林驿站画成绘本插页，用深蓝墨线勾出屋檐和树冠，给送信的小鸟留出浅色背景。
- EN　Illustrate a forest post office like a storybook page, with inky blue outlines on roofs and trees and a pale backdrop behind the bird courier.
- 检查　驿站画面缩小时仍能认出送信的小鸟和目的地。

### G016 画面柔和，有颜料晕开的感觉 / 水彩渲染 / Watercolor Rendering
用透明叠色、边缘积色和纸纹模拟水彩。
- 中文　用水彩渲染雨后的湖畔，让远山湿画法晕开，沿岸草丛边缘略积色，踏脚石保持清楚。
- EN　Render the lakeside in watercolor with wet-on-wet hills, pigment pooling at the grass edges and crisp stepping stones.
- 检查　远景有自然晕染，近处每块可踩的石头都分得开。

### G017 想有剪纸层层叠起来的感觉 / 剪纸风格 / Paper Cutout
平面色片依靠切边和层间投影产生空间感。
- 中文　用剪纸风格搭一座戏院，把台口、演员和布景分成三层，在相邻纸片间保留窄而柔的投影。
- EN　Build a paper-cutout theater with separate layers for the proscenium, actors and scenery, and soft narrow shadows between sheets.
- 检查　角色移动时仍像独立纸片，前后层次没有粘连。

### G018 想很简洁，还是能看出立体感 / 低多边形风格 / Low Poly
用少量大切面概括物体体积。
- 中文　用低多边形风格塑造溪谷，以几块大切面概括岩壁，让石头转折靠明暗区分，减少细碎纹理。
- EN　Model the ravine in low poly with broad rock planes, clear changes in light across facets and minimal surface noise.
- 检查　石壁有明确切面，远看不会碎成一片噪点。

### G019 想有复古掌机的味道 / 像素美术 / Pixel Art
以统一像素网格和精简色阶塑造图案。
- 中文　为夜市采用像素美术，统一角色与店铺的像素尺度，用有限色阶画灯笼，保持移动时边缘稳定。
- EN　Use pixel art for the night market with a shared pixel grid, a short color ramp for lanterns and stable edges during camera motion.
- 检查　慢慢平移镜头，像素大小一致，灯笼边线不闪烁。

### G020 像能一块块拼装起来的玩具 / 体素美术 / Voxel Art
用有体积的网格块搭建三维世界。
- 中文　用统一体素单元搭建浮岛菜园，以阶梯状块面表现坡地和树冠，让每块可耕地都有清晰边界。
- EN　Build a floating garden from uniform voxels, step the slopes and tree crowns, and give each farm plot a clear boundary.
- 检查　转动镜头时形体保持立体，地块和台阶容易辨认。

### G021 三维人物也想有动画片的感觉 / 赛璐璐着色 / Cel Shading
将连续的光影简化成边界明确的明暗色块。
- 中文　为小镇邮差使用赛璐璐着色，脸部只留亮面和阴影两级，衣褶增加一档暗色，轮廓线随距离减细。
- EN　Cel-shade the courier with two tones on the face, a deeper tone in fabric folds and outlines that thin with distance.
- 检查　角色转头时明暗分区清晰，阴影边界不会乱跳。

### G022 希望建筑像画家亲手画过 / 手绘贴图 / Hand-Painted Textures
把笔触、材质变化和局部色差画进模型表面。
- 中文　为竹林小屋手绘木板和瓦片贴图，沿木纹排笔，在经常踩踏的门槛上加一小片褪色。
- EN　Hand-paint the cottage planks and tiles, follow the wood grain with brushstrokes and fade the well-used doorstep.
- 检查　靠近能看见顺着结构的笔触，磨损集中在常用位置。

### G023 颜色好看但每个地方都像同一张图 / 色彩脚本 / Color Script
用一组小色稿规划场景之间的情绪变化。
- 中文　为小镇晨间、竹林午后和夜晚集市画三幅色彩脚本，让暖黄灯光贯穿三幕，环境色逐步转冷。
- EN　Paint three color keys for morning in town, afternoon in the grove and the night market. Keep golden lamps as the surroundings grow cooler.
- 检查　三张色稿并排时能读出时间变化和共同的主色线索。

### G024 不同建筑想看起来属于同一个世界 / 形状语言 / Shape Language
让一组反复出现的形状传达共同气质。
- 中文　让小镇建筑共享圆拱形状语言，在门洞、窗框和屋檐收边重复圆弧，分别用高度和屋顶区分店铺。
- EN　Repeat rounded arches across doorways, window frames and eaves, then vary roof shapes and heights to distinguish the shops.
- 检查　挡住招牌仍能分辨各店铺，也看得出它们属于同一镇。

## 镜头与构图

### G025 像从上面看一张立体地图 / 等距投影 / Isometric Projection
三条空间坐标轴以相同缩放比例投到画面上。
- 中文　为聚落总览设置等距投影，保留屋顶和两侧立面，让方形地块在近处与远处显示为等大的菱形。
- EN　Use isometric projection for the settlement overview. Show roofs and two façades, with equal diamond tiles across the map.
- 检查　同尺寸地块在画面上下等大，三条轴投影后的单位长度相等。

### G026 摆家具时远处也别缩小 / 正交投影 / Orthographic Projection
去掉近大远小，让同尺寸物体便于对齐。
- 中文　在房间布置模式切换到正交俯视，显示家具占地轮廓，让桌边与地砖网格平行对齐。
- EN　Switch to a top-down orthographic view in furnishing mode with visible footprints and table edges aligned to the floor grid.
- 检查　同一把椅子移到房间另一端，屏幕上的尺寸保持一致。

### G027 走进巷子时想有身临其境的感觉 / 透视投影 / Perspective Projection
通过近大远小与线条汇聚表现距离。
- 中文　以角色视线高度用透视镜头拍石板巷，让屋檐向钟楼方向汇聚，收窄过宽的视角以减少边缘拉伸。
- EN　Frame the lane at eye level in perspective. Converge the eaves toward the tower and narrow the field of view to limit edge stretching.
- 检查　远处钟楼有纵深，画面边缘的圆形招牌没有明显拉长。

### G028 主角老在正中间有点呆 / 三分法 / Rule of Thirds
把重要对象安排在三等分线或交点附近。
- 中文　在湖边对话镜头中把旅人放在左侧三分线上，视线朝右，让远处小船落在另一侧交点附近。
- EN　Place the traveler on the left third looking right across the lake, with the distant boat near the opposite intersection.
- 检查　人物视线前留有空间，小船与人物不会重叠。

### G029 玩家进场后不知道先看哪 / 引导线 / Leading Lines
让道路、光带或建筑边缘自然指向目标。
- 中文　从村口进入时让石板路、矮墙和屋檐的走向共同指向公告栏，在路口留出无遮挡的视线。
- EN　Guide the path, low wall and eaves toward the noticeboard and keep it visible from the village entrance.
- 检查　隐藏任务箭头后，首次进场的玩家仍会先注意公告栏。

### G030 想有透过树丛偷看秘境的感觉 / 框中框 / Frame Within a Frame
用近处物体的边缘围出第二个取景框。
- 中文　让近处的树干与交错枝叶围成天然画框，在开口里露出发亮的泉眼，避开角色移动路线。
- EN　Frame a glowing spring between two foreground trunks and their branches while keeping the walking route unobstructed.
- 检查　泉眼被自然包围，角色穿行时未被树枝长时间挡住。

### G031 画面太满，想安静一点 / 负空间 / Negative Space
主动留出细节少的区域衬托重点。
- 中文　在夜晚码头把人物和孤灯集中在画面右下方，留出大面积平静水面，只用一条倒影连接两者。
- EN　Group the figure and lamp in the lower right of the pier scene. Leave open water with a single reflection linking the two areas.
- 检查　缩成小图后仍能认出人物与孤灯，水面没有抢眼杂物。

### G032 横向移动时景色像一张墙纸 / 视差滚动 / Parallax Scrolling
不同距离的景物以不同速度掠过画面。
- 中文　为横版山谷分出近处芦苇、中段步道和远山三层，镜头平移时让芦苇移动最快，远山最慢。
- EN　Split the side-scrolling valley into reeds, a trail and distant peaks. Scroll the reeds fastest and the peaks slowest.
- 检查　横移可感到前后距离，角色脚下的步道与碰撞位置一致。

### G033 想让眼睛先看清手里的小东西 / 焦点转移 / Rack Focus
同一镜头内把清晰焦点从一个对象移到另一个。
- 中文　在发现种子的短镜头中，先对焦掌心，再随角色抬头把焦点平稳移向远处发芽的花圃。
- EN　Start the discovery shot focused on a seed in the palm, then smoothly pull focus to the sprouting garden as the character looks up.
- 检查　种子和花圃依次清楚，焦点只转移一次，操作恢复时画面清晰。

### G034 跑动时总看不清前面的路 / 镜头前瞻 / Camera Look-Ahead
镜头向移动方向预留更多可见范围。
- 中文　角色沿山路持续奔跑时，让镜头向前方缓移以露出弯道，短暂回头时保留原构图，停步再回中。
- EN　Ease the camera ahead of a running character to reveal bends, ignore brief glances back and recenter after stopping.
- 检查　跑到弯道前就能看见转弯口，快速左右轻点不会来回甩镜头。

### G035 人物动一点画面就跟着晃 / 镜头死区 / Camera Dead Zone
让角色在画面中心的小范围内活动时镜头保持静止。
- 中文　给采集场景设置镜头死区，允许角色在相邻两株花间移动，越过边界后再平滑跟随。
- EN　Add a camera dead zone around two adjacent flowers. Keep the view still while gathering and ease into a follow beyond the boundary.
- 检查　采两株相邻花时背景稳定，走远后角色仍在画面内。

### G036 进屋后经常被墙挡住 / 遮挡淡出 / Occlusion Fading
仅淡化镜头与角色之间挡住视线的物体。
- 中文　当角色走到室内隔墙后，平滑淡出挡住上半身的墙段，角色离开后恢复原样，其他墙面保持实心。
- EN　Fade only the wall segment obscuring the character’s torso, then restore it when the character clears the wall. Keep other walls opaque.
- 检查　沿墙角来回走，角色持续可见，相邻房间不会整片消失。

## 场景与关卡

### G037 小镇铺得太散，缺一个中心 / 中心辐射式关卡 / Hub and Spoke
把常用地点集中在中心，让不同路线通向各自的目的地。
- 中文　以树下广场作小镇中心，将邮局与集市放在广场边，三条支路分别通往林地、竹屋和风车。
- EN　Center the town on a tree-lined plaza with a post office and market. Lead separate paths toward the woods, bamboo cottage and windmill.
- 检查　从广场能分清三条支路，日常采购不需要跑遍外围。

### G038 地图走着走着就迷路了 / 地标 / Landmark
让一个醒目的固定目标帮助玩家判断方位。
- 中文　把风车放在草甸制高点，从桥头和果园都能看到旋转叶片，压低视线方向上的树冠。
- EN　Place a windmill on the ridge. Lower tree canopies along the sightlines so its turning sails are visible from both bridge and orchard.
- 检查　站在桥头、果园，关闭小地图也能指出风车方向。

### G039 探索完不想原路折返 / 回环路径 / Looping Path
把路线尾端接回熟悉的区域，减少走回头路。
- 中文　让竹林深处的发现路线穿过瀑布背后，绕到村口石桥下，再从已见过的台阶回到广场。
- EN　Route the grove trail behind the falls, under the village bridge and back up a familiar staircase into the plaza.
- 检查　沿路线走一圈能回到起点，沿途没有被迫重复经过的长走廊。

### G040 每次来这个地方都要绕好远 / 可解锁捷径 / Unlockable Shortcut
首次探索后，玩家能打开更短的通路。
- 中文　让玩家首次绕山到达山顶花园后，从内侧放下绳梯，此后可以从村边沿梯直达花园。
- EN　After the first climb to the hilltop garden, let players lower a rope ladder that creates a direct route from the village.
- 检查　初次必须走山路，放下绳梯后重进地图仍可走捷径。

### G041 树林像均匀撒上去的 / 成簇布局 / Clustering
把相似物体成组布置，在组与组之间留出空隙。
- 中文　在音乐林地把树木按疏密不同的树丛布置，以一株高树带几株幼苗，让林间空地露出石琴。
- EN　Plant uneven groups of trees in the music grove, pairing tall trees with saplings and leaving a clearing around the stone chimes.
- 检查　俯看能分出若干树丛和空地，行走路线没有被幼苗堵住。

### G042 房间像样板间，没生活气 / 环境叙事 / Environmental Storytelling
让物件的关系暗示刚刚发生过的事。
- 中文　在作家的竹屋里摆半杯茶、翻开的手稿和挪开的椅子，让窗边飘入的雨点打湿纸角。
- EN　Set a half-full cup, an open draft and a pushed-back chair in the writer’s cottage. Let rain from the window dampen a page corner.
- 检查　不读说明文字，也能从物件推测主人刚离开书桌。

### G043 有些地方看起来能走却过不去 / 可供性 / Affordance
让形状、尺度和表面特征暗示可执行的动作。
- 中文　让可攀爬的岩壁伸出连续的平整手点，普通峭壁保持陡直，入口处先给一个低矮攀爬段。
- EN　Add a continuous series of flat handholds to climbable rock, keep other cliffs sheer and introduce climbing on a short ledge.
- 检查　关掉提示图标后，玩家仍能区分可攀爬与不可攀爬的岩壁。

### G044 总靠任务箭头带路太生硬 / 视觉线索路径 / Breadcrumb Trail
用间隔出现的小线索把玩家引到下一个地点。
- 中文　从码头散落几片蓝色花瓣，每个岔口都让下一簇花瓣可见，最后通向开满蓝花的隐蔽庭院。
- EN　Scatter blue petals from the dock to a hidden courtyard in bloom. Make the next cluster visible at each fork.
- 检查　关闭导航后，跟随花瓣能抵达庭院，转弯处线索不断。

### G045 进到大场景时缺少惊喜 / 空间收放 / Compression and Release
先限制视野，再突然展开更大的空间。
- 中文　让玩家沿狭窄竹廊走过一处转角，出口突然展开成湖面和远山，给第一眼的湖景留出空地。
- EN　Lead players around a bend in a narrow bamboo passage, then open onto a broad lake and distant mountains with a clear viewing area.
- 检查　过弯前看不到湖面全景，出廊时视野明显打开。

### G046 好玩的地方离得忽远忽近 / 兴趣点分布 / Point of Interest Distribution
按实际行走体验安排值得驻足的地点。
- 中文　沿河岸步道依次安排观鱼台、旧船和茶摊，按步行时间调整间隔，给观景路段留一段安静空隙。
- EN　Space a fish lookout, old boat and tea stall along the river by walking time, leaving a quiet stretch for the view.
- 检查　走完整条路，能记录每个停留点，活动没有挤在同一个路口。

### G047 怕精细做完才发现房间不好走 / 灰盒原型 / Grayboxing
先用简单几何体检验尺度、视线和动线。
- 中文　先用方块搭出两层竹屋与家具，按实机角色尺寸测试上楼、绕床和开门，再确定楼梯与过道宽度。
- EN　Block out the two-story cottage and furniture. Test stairs, bedside clearance and doors with the playable character before fixing passage widths.
- 检查　原型中能完整走到床边、开门和掉头，镜头不会卡在楼梯里。

### G048 整条街复制感太强 / 模块化场景 / Modular Environment Design
复用尺寸兼容的建筑部件，组合出不同外观。
- 中文　用同一组墙片、门窗和屋檐搭建三家小店，改变面宽、入口朝向和雨棚组合，保持接缝对齐。
- EN　Build three shops from one kit of walls, windows, doors and eaves. Vary frontage, entry angle and awnings while keeping seams aligned.
- 检查　三家店从远处能区分，近看转角和门窗都没有穿插缝隙。

## 角色设计

### G049 远看认不出谁是谁 / 剪影辨识度 / Silhouette Readability
仅靠外轮廓就能认出角色。
- 中文　给邮差、园丁和乐师分别设计斜挎邮包、宽檐草帽与弧形琴盒，用纯黑剪影检查彼此差异。
- EN　Distinguish the courier, gardener and musician by a satchel, wide straw hat and curved instrument case. Test them as black silhouettes.
- 检查　缩到实际游戏尺寸并涂黑后，三名角色仍能分辨。

### G050 想要可爱，别头太大腿太短 / 头身比 / Head-to-Body Ratio
用头高量全身高度，控制角色的夸张程度。
- 中文　为小镇向导画三头身和四头身两版，保持脸型服装一致，比较走路时膝盖位置与手脚活动空间。
- EN　Draw three-head-tall and four-head-tall versions of the guide in the same outfit. Compare knee placement and limb clearance in a walk.
- 检查　两版并排看得出比例区别，走路时手脚轮廓不被衣摆挡住。

### G051 正面可爱，侧面却像被压扁了 / 角色转面图 / Character Turnaround
让同一角色在各角度保持体积和特征一致。
- 中文　为猫头鹰伙伴画正面、四分之三侧面、正侧面和背面，统一眼线与肩高，标清前额弧度和尾羽长度。
- EN　Draw front, three-quarter, profile and back views of the owl. Align eye and shoulder guides and define the forehead curve and tail length.
- 检查　四视图对齐后，头部厚度、眼位和尾羽起点能互相对应。

### G052 想一看就知道他们各有多高 / 角色身高对照图 / Character Lineup
把多名角色放在同一基准线上比较相对体量。
- 中文　让小镇居民、宠物和主角站在同一地线上，旁边放常见的门与长椅作参照，保留每个角色的自然站姿。
- EN　Line up residents, pets and the protagonist on one baseline with a standard door and bench for scale. Keep natural standing poses.
- 检查　角色坐上长椅或站在门边时，身高关系和对照图一致。

### G053 人物站着很僵硬 / 动作线 / Line of Action
一条贯穿身体的主曲线概括姿态方向。
- 中文　让探头看花的园丁从后脚跟到头顶形成向前弯的动作线，双手背在身后，重心落在前脚上。
- EN　Arc the gardener’s pose from the back heel to the crown as they lean toward a flower, hands behind the back and weight on the front foot.
- 检查　只看侧面剪影也能读出向前探看的好奇感。

### G054 希望表情有细微区别 / 表情设定表 / Expression Sheet
固定脸部结构，分别设计不同情绪下的五官变化。
- 中文　为猫头鹰画放松、困倦、迟疑、惊喜四种表情，保持眼距和喙形一致，仅调整眼睑、瞳孔与眉羽。
- EN　Draw relaxed, sleepy, hesitant and delighted expressions for the owl. Keep the eye spacing and beak shape fixed and vary lids, pupils and brow feathers.
- 检查　隐藏文字标签后，观察者能分清困倦和迟疑。

### G055 想让角色先用眼神打招呼 / 视线方向 / Eye Direction
瞳孔和头部朝向告诉玩家角色在关注谁。
- 中文　玩家从书架旁靠近时，让店主先把视线从书页移向玩家脸部，再微微抬头，离开后继续读书。
- EN　As the player approaches the shelf, shift the bookseller’s gaze from the page to the player’s face, then lift the head slightly. Resume reading when they leave.
- 检查　从左右不同方向靠近，眼神都能落到玩家所在位置。

### G056 人物细节多，脸却不吸引人 / 视觉焦点 / Focal Point
让明暗和色彩反差集中在最值得注意的部位。
- 中文　把向导最明亮的色块和最清楚的明暗交界留在脸部，降低靴扣与腰带的反光，简化衣摆花纹。
- EN　Reserve the brightest color and sharpest value contrast for the guide’s face. Soften highlights on buckles and simplify the hem pattern.
- 检查　把角色图缩小或转为灰度，视线仍先落在脸部。

### G057 换了衣服别把动作也换掉 / 模块化角色 / Modular Characters
把身体、服装和配件分开制作，复用兼容的骨架与动作。
- 中文　将猫头鹰的身体、披风与邮包分成可替换部件，沿用同一套基础骨架，分别预览行走、坐下和挥翅。
- EN　Separate the owl’s body, cape and satchel into swappable parts on a shared base rig. Preview walking, sitting and wing waves with each outfit.
- 检查　切换服装后动作继续播放，坐下和挥翅都没有明显穿模。

### G058 圆滚滚的身体像刻满了花纹 / 细节层级 / Primary, Secondary and Tertiary Forms
先看整体体积，再看局部结构，最后才是细节。
- 中文　先塑造猫头鹰圆润的头身大形，再分出翅膀和胸羽体块，仅在翼尖点缀几片细羽，弱化胸前刻痕。
- EN　Block out the owl’s rounded head and body, then define wing and chest masses. Reserve fine feather shapes for the wingtips and soften chest grooves.
- 检查　远看轮廓完整，中景能分辨翅膀，放大后才看见细羽。

### G059 想看出角色经历过什么 / 服装叙事 / Costume Storytelling
用穿戴方式、修补和旧物讲出身份与经历。
- 中文　给常走山路的邮差设计磨白的肩带、补过的膝盖和防雨信封袋，让磨损位置对应背包与跪地动作。
- EN　Dress the mountain courier with a faded shoulder strap, patched knees and a rainproof mail pouch. Match wear to carrying and kneeling.
- 检查　看服装能推断角色常在户外送信，磨损位置与动作吻合。

### G060 角色一动脸和关节就变形 / 布线走向 / Edge Flow
让模型网格顺着眼口和关节的变形方向排列。
- 中文　沿角色眼睑、嘴角和肘部安排连续环线，用眨眼、微笑与屈肘姿态检验网格，再修正拉扯位置。
- EN　Route edge loops around eyelids, mouth corners and elbows. Test blinks, smiles and bent elbows, then adjust areas that stretch.
- 检查　闭眼时眼皮贴合，微笑和屈肘时表面不塌陷或扭成尖角。

## 材质与光照

### G061 木头、铜器和石头看着都像塑料 / 基于物理的渲染 / Physically Based Rendering
让不同表面按材料特性反射环境光。
- 中文　在同一窗光下用物理材质表现木桌、裸铜壶和石碗，分别调节金属度与粗糙度，保持统一曝光。
- EN　Render a wood table, bare copper pot and stone bowl under the same window light. Set metallic and roughness values per material and lock exposure.
- 检查　转动光源仍能辨认木、铜和石材，三者反光方式有差异。

### G062 下雨后的石路想有湿润的感觉 / 粗糙度贴图 / Roughness Map
一张图控制物体各处反射是清晰还是散开。
- 中文　给雨后石板路制作粗糙度贴图，低洼处保留集中的灯影，石缝与凸起处让反射逐渐散开。
- EN　Paint a roughness map for wet paving with sharper lamp reflections in puddles and broader, softer reflections on raised stones and seams.
- 检查　斜看能辨认积水和干燥边缘，整条路没有变成一面镜子。

### G063 近看墙上想有细微凹凸 / 法线贴图 / Normal Map
改变表面受光方向，模拟细小起伏而不改外轮廓。
- 中文　把石墙的细小凿痕烘焙到法线贴图中，大缺口保留真实几何，使用侧光检查沟槽方向和深浅。
- EN　Bake fine chisel marks into the stone wall’s normal map, keep large chips in the geometry and check groove direction under side lighting.
- 检查　移动侧光时凹痕方向正确，墙体外沿的大缺口仍有轮廓。

### G064 房间明明有家具却像漂在空中 / 接触阴影 / Contact Shadows
在物体紧贴地面的地方补足短而细的投影。
- 中文　在床脚、茶壶底部和角色鞋底加入贴合接触面的短阴影，物件抬起时让阴影自然分离。
- EN　Add short contact shadows under bed feet, the teapot base and the character’s soles. Let shadows separate naturally as objects lift.
- 检查　茶壶落桌时有接触感，提起时壶底不会粘着一块黑斑。

### G065 竹屋里阴影太死黑 / 间接光 / Indirect Lighting
光照到墙面或地板后反弹，照亮背光面。
- 中文　让午后阳光落在浅色木地板上，利用暖色反弹光照亮桌下与床侧，同时保留窗边的明亮区域。
- EN　Let afternoon sun hit pale floorboards. Use warm bounced light under the desk and beside the bed while keeping the window area bright.
- 检查　桌下能看见木纹，背光面比向光面暗，窗边没有白成一片。

### G066 角色一走进树林就和背景融在一起 / 轮廓光 / Rim Lighting
从侧后方给轮廓的一部分勾出亮边。
- 中文　在傍晚林地从侧后方给角色加一束暖色轮廓光，让发梢和肩部从深色树丛中分离。
- EN　Add a warm rim light from behind and to one side in the dusk grove. Separate hair tips and shoulders from the dark foliage.
- 检查　深色背景前能分清头肩外缘，背光侧没有整圈发亮的描边。

### G067 想看到阳光从树缝里穿下来 / 体积光 / Volumetric Lighting
光在雾气或尘埃里散射，形成可见的光束。
- 中文　让清晨斜阳穿过竹叶，在薄雾里形成几束断续体积光，随树叶轻摆改变光斑，保留小径对比。
- EN　Break low morning sunlight into a few volumetric shafts through misty bamboo. Let swaying leaves shift the patches of light and keep the path legible.
- 检查　光束起点对应叶片空隙，逆光行走仍能看清路。

### G068 远山和近处树木挤在同一层 / 空气透视 / Atmospheric Perspective
随距离拉远降低对比，让颜色向远处天空的颜色靠拢。
- 中文　把山谷分成近景树丛、中景村落和远山，依距离降低反差与饱和度，让山脊逐渐融入蓝灰雾气。
- EN　Separate foreground trees, middle-distance homes and distant peaks. Reduce contrast and saturation with distance and fade ridges into blue-gray haze.
- 检查　缩略图里能分清三个距离层次，村落轮廓依然清楚。

### G069 想有光透过薄叶子的感觉 / 透射光 / Light Transmission
让背后的光穿过薄材质，显出厚薄差异。
- 中文　为荷叶设置透光材质，让逆光下的薄叶面呈浅绿，较厚叶脉保持深色，转到正面恢复柔和漫反射。
- EN　Give lotus leaves light transmission so thin areas glow pale green against the sun while veins stay darker. Keep front lighting diffuse.
- 检查　绕到叶片背光面透亮感增强，正反面都能分辨叶脉。

### G070 想看水面把光映到桥底 / 焦散 / Caustics
光被起伏水面折射或反射后，聚成流动亮纹。
- 中文　在浅溪石床和桥拱底部加入水面焦散，让细亮纹随波纹缓慢变形，并在远离水面的区域淡出。
- EN　Add water caustics to the streambed and the underside of the arch. Move the bright patterns with the ripples and fade them away from the water.
- 检查　亮纹随水运动，岸上干燥区域没有同样的滚动纹路。

### G071 灯光想有朦胧感又不刺眼 / 辉光 / Bloom
让高亮区域在周围产生柔和光晕。
- 中文　为夜市灯笼加少量辉光，只让最亮的灯芯向外扩散，保留纸面纹理和旁边招牌的字形。
- EN　Apply subtle bloom to the brightest lantern cores in the night market. Preserve paper texture and lettering on nearby signs.
- 检查　灯芯有柔光，灯笼边缘、纸纹和旁边的小字都可辨认。

### G072 傍晚想有电影里的暖冷层次 / 色彩分级 / Color Grading
统一调整明部、中间调和暗部的色彩关系。
- 中文　为黄昏街道做色彩分级，让窗光偏琥珀、阴影偏蓝灰，保护角色肤色与任务标识原有的辨识度。
- EN　Grade the dusk street with amber window highlights and blue-gray shadows. Preserve natural skin tones and the readability of objective markers.
- 检查　来回切换街角镜头时冷暖一致，肤色自然，任务标识容易认出。

## 动画与特效

### G073 动作总是突然开始 / 预备动作 / Anticipation
正式动作前先有一个短暂的准备姿势。
- 中文　让猫头鹰起飞前轻屈双腿、收拢翅膀，再蹬地展翅，输入后马上进入预备姿态。
- EN　Have the owl bend its legs and tuck its wings before pushing off into flight. Start the anticipation pose immediately on input.
- 检查　按下按键即有变化，抬脚离地前能看出即将起飞。

### G074 落地没有重量感 / 挤压与拉伸 / Squash and Stretch
用短暂形变表现受力和弹性，尽量保持体积。
- 中文　让果冻精灵落地时先压扁并向两侧展开，再轻微回弹恢复原形，保持整体体积和脚底接触点。
- EN　Squash the jelly sprite on landing, widen it sideways and let it rebound gently. Preserve volume and keep the contact point grounded.
- 检查　逐帧看落地有压缩和回弹，身体没有忽大忽小或穿地。

### G075 手臂抬起来像机械杆 / 弧线运动 / Arcs
关节转动让末端沿自然曲线运动。
- 中文　让邮差挥手时以肩肘带动手腕，手掌沿弧线抬起和落下，在方向转折处短暂减速。
- EN　Lead the courier’s wave from the shoulder and elbow. Carry the palm along an arc and ease through each change of direction.
- 检查　查看手腕轨迹能看到平滑弧线，方向改变时没有折角。

### G076 停下来时衣服也瞬间僵住 / 跟随动作 / Follow-Through
身体停下后，柔软部分因惯性继续运动片刻。
- 中文　角色跑到站台停下时，让围巾向前甩出再回落，末端比领口更晚静止，避免穿过角色身体。
- EN　When the runner stops at the platform, swing the scarf forward and let it settle from collar to tip without clipping the body.
- 检查　身体先停，围巾末端随后回落，静止时不再抖动。

### G077 转身时整个身体像一块木板 / 重叠动作 / Overlapping Action
身体各部分在略有错开的时间里共同完成动作。
- 中文　让听见铃声的店主先转眼睛和头，肩膀随后转动，最后调整脚步，前后动作自然重叠。
- EN　Have the shopkeeper turn eyes and head toward the bell first, followed by the shoulders and a step. Overlap the phases smoothly.
- 检查　慢放能看见各部位依次启动，整段动作没有分段停顿。

### G078 待机时想有生命感 / 次要动作 / Secondary Action
用不抢戏的小动作补充主要动作和情绪。
- 中文　让正在读书的居民偶尔用手指沿书页移动，翻页前轻轻换一下坐姿，视线始终跟随文字。
- EN　While a resident reads, occasionally trace a line with a finger and shift posture before turning a page. Keep the gaze on the text.
- 检查　看得出人物在专心读书，小动作没有盖过翻页动作。

### G079 走路切跑步时像跳了一帧 / 动画混合 / Animation Blending
按速度或方向平滑过渡不同动作片段。
- 中文　根据移动速度混合慢走、快走和跑步动作，对齐左右脚着地的节拍，让加减速时步幅自然变化。
- EN　Blend stroll, brisk walk and run cycles by speed. Match foot contacts and vary stride length smoothly through acceleration and braking.
- 检查　反复加减速时没有突然换脚、姿态跳变或明显滑步。

### G080 上下坡时脚悬在半空 / 足部逆向运动学 / Foot Inverse Kinematics
用地面的实际位置反推腿部关节应该怎样弯曲。
- 中文　用足部逆向运动学让角色脚底贴合坡地和台阶，支撑脚落地时锁定接触点，随两脚高差轻调骨盆高度。
- EN　Fit each foot to slopes and steps using inverse kinematics. Lock planted feet and adjust pelvis height to bridge uneven ground.
- 检查　停在高低台阶之间，两脚都能贴地，膝盖弯曲方向自然。

### G081 希望角色穿过草丛会留下动静 / 交互式植被 / Interactive Foliage
附近植物会对角色通过的位置和方向作出反应。
- 中文　让草叶沿角色经过的方向顺势弯下，离开后分批回弹，缩小作用范围以保留远处自然风摆。
- EN　Bend grass along the character’s path and let blades spring back at staggered times. Keep distant grass moving only with the wind.
- 检查　绕弯穿过草地时可看出经过的路线，远处草丛没有同步倒伏。

### G082 想让花瓣自然飘落 / 粒子系统 / Particle System
用大量小元素分别控制出生、运动和消失。
- 中文　在樱花树冠下分散生成花瓣粒子，随机改变大小与旋转速度，受同一阵风推动，落地后逐渐淡出。
- EN　Emit petals across the cherry canopy. Vary size and spin, move them with the same gust and fade each petal after landing.
- 检查　花瓣有共同风向但轨迹各异，地面附近没有突然消失的整批花瓣。

### G083 想看清萤火虫飞过的路线 / 拖尾效果 / Trail Effect
在移动物体经过的路径上暂时保留一条逐渐变淡的痕迹。
- 中文　让引路萤火虫身后留下一段逐渐变细的暖色光迹，转弯时顺滑衔接，停下后让尾迹自然消散。
- EN　Leave a short, tapered amber trail behind the guiding firefly. Smooth the bends and fade the trail as it comes to rest.
- 检查　快速转弯没有断线，停下后画面不残留亮斑。

### G084 踩过雪地像什么都没发生 / 贴花 / Decals
把局部图案投到已有表面，表现痕迹或附着物。
- 中文　角色每次脚掌落在积雪上时生成一枚朝向正确的足迹贴花，区分左右脚，随新雪落下逐渐变淡。
- EN　Project a footprint decal at each step on snow. Match orientation and left or right foot, then fade the marks under fresh snowfall.
- 检查　绕圈行走时足迹方向吻合脚步，在石板上不会出现雪印。

## 音效与反馈

### G085 闭上眼也想听出身在哪儿 / 环境声景 / Soundscape
把持续的背景声与偶尔出现的细节声组合成地点的听觉特征。
- 中文　为竹林小屋铺一层轻风声，近处穿插竹节碰撞，远处偶尔传来水车吱呀声，给鸟鸣留出间隙。
- EN　Layer light wind around the bamboo cottage, add nearby bamboo knocks and a distant waterwheel, and leave pauses between bird calls.
- 检查　关掉画面对比竹林和码头，能凭声音分清两个地点。

### G086 只靠耳朵也能找到那只小鸟 / 空间音频 / Spatial Audio
声音随听者与声源的相对位置改变方向和距离感。
- 中文　把鸟鸣固定在树冠里的鸟巢上，玩家转身时更新声音方位，沿小路走近时逐渐增强直达声。
- EN　Anchor the bird calls to a nest in the canopy. Update their direction as the player turns and raise the direct sound on approach.
- 检查　戴耳机原地转身，声音始终指向同一棵树。

### G087 进了屋外面还像在耳边下雨 / 声音遮挡 / Audio Occlusion
墙和门会减弱穿过它们的声音，尤其是高频细节。
- 中文　让木门关上后屋外雨声变轻、变闷，开门时逐渐恢复雨点的清脆感，保留室内炉火的原声。
- EN　Muffle and soften outdoor rain behind a closed door. Restore the crisp patter as the door opens and leave the indoor fire unchanged.
- 检查　反复开关门，雨声明暗随之变化，炉火音色不变。

### G088 脚踩下去没感觉 / 拟音 / Foley
用贴合动作与材质的细节声表现触感和重量。
- 中文　给邮差补上脚步拟音，鞋底落地时木桥发出空响，碎石路发出细响，踩进浅水时带出水花声。
- EN　Sync the courier’s footfalls to hollow knocks on a wooden bridge, a gravel crunch on paths and small splashes in shallow water.
- 检查　跨过三种路面，落脚的瞬间就能听出材质切换。

### G089 每次敲木头都像同一条录音 / 采样轮替 / Round Robin Sampling
同一动作轮流使用几段音色接近的录音。
- 中文　为木工作坊的敲击动作录制四个力度接近的版本，按次序轮换播放，重敲另用一组采样。
- EN　Record four similar taps for the workshop and cycle through them in order. Use a separate sample set for heavier knocks.
- 检查　连续轻敲八次，能听见细微差异，力度不会忽轻忽重。

### G090 人物一说话就被音乐盖住 / 侧链闪避 / Sidechain Ducking
人声出现时自动压低伴奏，话音结束后再恢复。
- 中文　用对白触发背景音乐的侧链闪避，让伴奏平滑降低，短暂停顿时维持低音量，整句结束后渐渐恢复。
- EN　Duck the score under dialogue, hold it down through brief pauses and ease it back up after the line ends.
- 检查　连续对白字句清楚，音乐不会跟着每次换气忽大忽小。

### G091 森林热闹起来时音乐也想跟着变 / 垂直分层配乐 / Vertical Reorchestration
把同一首乐曲拆成同步声部，按游戏状态增减乐器。
- 中文　音乐林地始终保留木琴旋律，第一位伙伴到场时加入弦乐，第三位到场时让手鼓从下一小节进入。
- EN　Keep a marimba melody in the grove. Add strings for the first companion and bring in hand drums on the next bar when the third arrives.
- 检查　伙伴先后进出，乐器数量随之变化，旋律没有重新起头。

### G092 希望一听旋律就想到某个伙伴 / 主导动机 / Leitmotif
反复使用一小段有辨识度的旋律代表某个角色或主题。
- 中文　给猫头鹰伙伴写一个上行三音动机，初次相遇时用长笛吹奏，夜间告别时用慢速八音盒重现。
- EN　Write a rising three-note motif for the owl companion. Introduce it on flute and reprise it slowly on music box at bedtime.
- 检查　换了速度和乐器，仍能哼出同一段旋律。

### G093 海浪循环几遍就听出接缝了 / 无缝循环 / Seamless Looping
让声音尾部自然接回开头，避免断音和突变。
- 中文　为海滩制作可循环的远浪底声，交叉淡化首尾，海鸥和近处拍岸声独立触发，打散重复节奏。
- EN　Crossfade the ends of the distant surf loop. Trigger gulls and nearby breakers separately to break up repetition.
- 检查　连续听完三轮，没有突然的空白、爆音或固定重复的鸟叫。

### G094 不看屏幕也想知道合成成功没 / 抽象提示音 / Earcon
给界面事件分配短小且约定明确的提示音型。
- 中文　给调香台设计两组提示音，配方成功时响起上行双音，原料不足时落下短促低音，控制在一秒内。
- EN　Use a rising two-note cue for a successful perfume blend and a short low note for missing ingredients. Keep both under a second.
- 检查　玩家熟悉提示音后，闭眼也能分辨成功和缺料。

### G095 旋钮转起来像在摸玻璃 / 触觉反馈 / Haptic Feedback
用细小振动提示操作经过的刻度、边界或状态。
- 中文　给手机上的收音机旋钮加刻度触感，每跨一格轻振一次，调准频道时给一次稍长的振动，提供关闭选项。
- EN　Add a light haptic tick per notch on the mobile radio dial, a longer pulse when tuned and an option to disable haptics.
- 检查　慢转时刻度和轻振一一对应，关闭振动后仍可看清频率。

### G096 琴键按下去声音和画面对不上 / 视听同步 / Audiovisual Synchronization
让声音起点与对应的画面动作对齐。
- 中文　让音乐解谜中的琴键按下、音符发声和灯点亮共用一次触发，连续快弹时逐音检查时序。
- EN　Trigger key depression, note onset and light from the same event in the music puzzle. Check timing note by note during fast runs.
- 检查　回看带声录屏，快速连弹时每个亮键都与对应音符同时出现。

## 游戏界面

### G097 希望看时间时还在故事里 / 游戏世界内界面 / Diegetic UI
把玩家需要的信息放在角色也能看见的世界物件上。
- 中文　让车站大钟跟随游戏时间走动，把下一班列车的出发时刻写在站牌上，走近后可放大查看。
- EN　Sync the station clock to game time. Put the next departure on the platform board and let players inspect it up close.
- 检查　隐藏屏幕角落的时钟，仍能在站台判断离发车还有多久。

### G098 平时别让一堆数字挡住风景 / 抬头显示 / Heads-Up Display (HUD)
游戏过程中覆盖在画面上的常用状态信息。
- 中文　精简探索时的抬头显示，平时仅保留方向标，开始攀爬才显示体力条，回到平地后淡出。
- EN　Keep only a compass during exploration. Show stamina when climbing starts and fade it out on level ground.
- 检查　走路、攀爬、落地三个阶段出现的信息与当前活动一致。

### G099 靠近什么就告诉我能做什么 / 情境提示 / Contextual Prompts
根据当前目标和可执行动作更新提示内容。
- 中文　玩家靠近水井时显示打水，提着满桶时改为放下，离开交互范围后收起提示，避免两个动作重叠。
- EN　Show Draw Water beside the well, switch to Set Down when carrying a full bucket and hide the prompt outside interaction range.
- 检查　空桶、满桶、离开三种状态的文字均与可用操作一致。

### G100 换工具时不想翻好几层菜单 / 径向菜单 / Radial Menu
把常用选项排成一圈，用方向选择。
- 中文　长按工具键展开六格轮盘，将水壶和铲子固定在不同方向，滑向图标后松手选中，回到圆心取消。
- EN　Hold the tool button to open a six-slot radial menu. Keep tools in fixed directions, release over an icon to select or return to center to cancel.
- 检查　单次按住和滑动就能换工具，回到圆心松手保留原工具。

### G101 地图上满是图标，根本找不到路 / 小地图 / Minimap
用缩略视图呈现附近道路、玩家位置和重要目标。
- 中文　给小镇做一张北向固定的小地图，加粗步道，用箭头表示玩家朝向，只标出当前目的地和附近出口。
- EN　Keep north up on the town minimap. Emphasize paths, show facing with an arrow and mark only the active destination and nearby exits.
- 检查　玩家转身时路网保持不动，在岔路口能判断该走哪一支。

### G102 头顶的名字都挤成一团 / 世界空间界面 / World-Space UI
界面元素锚定在三维场景里，跟随对应对象移动。
- 中文　把居民名牌锚定在头顶，靠近时只展开玩家正注视的居民姓名，其余缩成小点，隔墙时隐藏。
- EN　Anchor nameplates above residents. Expand only the name of the person in focus, collapse others to dots and hide labels behind walls.
- 检查　穿过拥挤集市，能认清正在交谈的人，远处姓名不会挡住近景。

### G103 比较两件装备总要来回切 / 对比提示框 / Comparison Tooltip
在一次查看中并列呈现当前物品与候选物品的差异。
- 中文　选中背包里的新鱼竿时，并排展示手中和候选鱼竿的长度与耐久，用正负号标出变化量。
- EN　Show equipped and selected fishing rods side by side with aligned length and durability values and signed differences.
- 检查　不离开物品列表即可说出新鱼竿哪项更好、哪项更差。

### G104 新手一打开制作台就懵了 / 渐进式披露 / Progressive Disclosure
先给出当前决定必需的信息，按需展开细节。
- 中文　制作台首层只列成品、所需材料和制作按钮，把材料来源与替代配方放进可展开的详情区。
- EN　Show the output, ingredients and craft button first. Put ingredient sources and alternate recipes in an expandable details panel.
- 检查　基础配方无需展开即可制作，缺料时能在同一页查到来源。

### G105 不用分辨颜色也能玩拼图 / 冗余编码 / Redundant Coding
用颜色、形状或文字等多种线索表达同一条信息。
- 中文　让红黄蓝三类拼图分别带圆、三角和方形刻纹，在对应插槽上重复刻纹，配对时同时高亮边框。
- EN　Pair red, yellow and blue pieces with circle, triangle and square engravings. Repeat each shape on its socket and highlight matching edges.
- 检查　切成灰度后仍能独立完成全部配对。

### G106 换成手柄还在提示按键盘 / 按键图示 / Input Glyphs
用实际控制器上的按键符号标示当前操作。
- 中文　让开门提示跟随最近使用的输入设备切换键帽或手柄图示，玩家改键后同步更新所有开门提示。
- EN　Switch door prompts between keyboard and gamepad glyphs based on the last device used. Update every door prompt after rebinding.
- 检查　改键后在两种设备间切换，屏幕图示始终对应实际开门键。

### G107 静音玩也别漏掉重要声音 / 无障碍字幕 / Closed Captions
用可开关字幕补充对白、说话者和关键环境声。
- 中文　为灯塔谜题提供可选字幕，标出说话者和画面外钟声的方向，用简短文字区分一响和两响。
- EN　Add optional captions to the lighthouse puzzle. Name speakers, indicate the direction of offscreen bells and distinguish one chime from two.
- 检查　关闭声音后，玩家仍能判断钟声方向、次数和说话者。

### G108 不同手机上按钮别被挤出屏幕 / 安全区域 / Safe Area
为屏幕开孔、圆角和系统手势区域预留空间。
- 中文　横屏时让地图和背包按钮避开摄像头与屏幕圆角，底部操作栏随系统手势区上移，背景延伸至屏幕边缘。
- EN　Keep map and inventory buttons clear of cutouts and rounded corners in landscape. Raise controls above the gesture area while the scene stays full bleed.
- 检查　在带开孔屏幕的两种横屏方向下，按钮完整可点，背景没有白边。

## 玩法与成长

### G109 画面好看，可玩两分钟就没事做了 / 核心循环 / Core Loop
把反复做的几件事连起来，让上一次的成果开启下一次行动。
- 中文　串起采花、调香、送礼和获得新花种四步，让新花种长出不同香材，下一轮能试出另一种配方。
- EN　Connect flower picking, perfume blending, gifting and earning seeds. Grow new ingredients from those seeds to open up recipes for the next round.
- 检查　完成第一轮后，玩家知道下一步能试什么，也拿到了所需的种子。

### G110 开场别让我读一堆教程 / 新手引导 / Onboarding
把第一次学习藏在可直接动手的小目标里。
- 中文　让新手先给门口的一盆花浇水，花开后出现一只引路蝴蝶，等玩家走到菜地再介绍种植。
- EN　Let beginners water a flower by the door. Have a butterfly emerge as it blooms and lead them to the garden before introducing planting.
- 检查　第一次玩的玩家能独立浇水并走到菜地，每次只需学习一个动作。

### G111 解谜别突然一下难十倍 / 难度曲线 / Difficulty Curve
按学习进度安排每一关新增的挑战。
- 中文　前三座灯塔依次教玩家旋转单面镜、串联两面镜、绕开遮挡物，每关沿用已经学会的反射规则。
- EN　Teach a single rotating mirror, then a two-mirror chain, then a route around an obstacle across three lighthouses. Reuse the same reflection rules.
- 检查　逐关对照解法，每次只多一种新要求，早先学的操作仍然有效。

### G112 卡住时给我一点启发就好 / 分级提示 / Tiered Hints
提示从模糊方向逐步增加到明确操作，由玩家决定看多少。
- 中文　给星图谜题做三级可选提示，先提醒观察星座轮廓，再点亮起始星，最后演示第一段连线。
- EN　Offer three optional star-map hints. Suggest checking outlines first, highlight the starting star next and finally demonstrate the first connection.
- 检查　逐次请求提示才出现下一层，看完第一层仍有独立解题空间。

### G113 掉下去也别白忙一场 / 柔性失败 / Soft Failure
失误会带来有限代价，同时保留大部分进度。
- 中文　让滑翔失误的玩家随上升气流回到最近平台，保留沿途收集的羽毛，只需重试刚才那段航线。
- EN　Lift gliders who miss a landing back to the nearest platform. Keep collected feathers and let them retry just the missed stretch.
- 检查　故意错过平台后羽毛数量不变，只需重新飞过失败段。

### G114 希望同一关能想出几种办法 / 多解谜题 / Multiple-Solution Puzzle
围绕同一目标设计几条都能成立的解法。
- 中文　让玩家可以修复引水渠，也可以用水桶逐次注水来升起浮桥，两条路线都能抵达对岸并完成任务。
- EN　Let players raise the floating bridge by repairing a canal or carrying buckets of water. Both routes should lead across and complete the quest.
- 检查　分别只用一种办法通关，两次都能触发任务完成。

### G115 成长别只剩下数字变大 / 横向成长 / Horizontal Progression
通过增加新能力拓宽选择，保留原有能力的用途。
- 中文　让园丁解锁能挪动幼苗的移植铲和能延时浇水的陶罐，保留水壶即时浇灌的优势。
- EN　Unlock a trowel for moving seedlings and a clay pot for delayed watering. Keep the watering can useful for immediate care.
- 检查　新工具各能解决一种新问题，旧水壶仍有最合适的场景。

### G116 选了不同答案，结果别都一样 / 有意义的选择 / Meaningful Choice
选择会产生玩家可以预见和观察到的不同结果。
- 中文　让玩家把有限木材用来修码头或搭舞台，选择前说明用途，次日分别开放摆渡或露天演出。
- EN　Let players spend limited timber on a pier or a stage. Explain the trade-off first, then unlock ferry rides or outdoor shows the next day.
- 检查　从同一存档做两次选择，次日可参加的活动确有区别。

### G117 攒下来的材料后面没地方用 / 资源消耗机制 / Resource Sink
为不断产生的资源提供持续且有吸引力的使用方式。
- 中文　让多余黏土可反复用于制作不同花纹的庭院砖，预览铺装效果和用量，确认后再扣除材料。
- EN　Let players spend surplus clay on patterned courtyard tiles. Preview the layout and material cost before committing to the layout.
- 检查　连续铺两次砖，黏土按预览扣除，取消预览时数量不变。

### G118 想让人主动把小镇逛一遍 / 探索奖励 / Exploration Rewards
在可选地点放置值得发现的故事、景色或新用途。
- 中文　在主路外的废弃温室留下一本植物日记和一袋稀有花种，让爱探索的人能带回花园试种。
- EN　Hide a plant journal and rare seeds in an abandoned greenhouse off the main path. Let curious visitors grow the flowers at home.
- 检查　绕路玩家能种出独有的花，沿主路走仍可完成主线。

### G119 想把遇到的小动物都记下来 / 收藏图鉴 / Collection Log
记录已发现的对象，并为尚未发现的内容留出线索。
- 中文　为林间动物做一本手绘图鉴，首次观察后填入写生与时间，未发现的条目只保留栖息地线索。
- EN　Create a field guide that adds a sketch and time on first sighting. Show only habitat clues for animals the player has yet to find.
- 检查　第一次观察能解锁条目，重复观察不会重复占格，未知动物仍有线索可寻。

### G120 两个人玩时都要有事做 / 非对称合作 / Asymmetric Co-op
让玩家掌握不同信息或能力，必须相互配合才能推进。
- 中文　设计双人灯塔谜题，一人从高处读出航标顺序，另一人在机房操作灯阵，每轮结束可以交换角色。
- EN　Build a two-player lighthouse puzzle. One player reads the beacon order from above while the other operates the lamps below. Offer a role swap after each round.
- 检查　交换角色后仍能通关，任何一方都无法独自看到线索并操作灯阵。

## NPC与世界模拟

### G121 小镇看起来没生活气 / 居民日程 / NPC Schedules
让居民按游戏时间在不同地点参与日常活动。
- 中文　给面包师安排清晨备料、上午开店和傍晚沿河散步的日程，留出从店铺步行到河边的时间。
- EN　Schedule dawn prep, morning shop hours and an evening riverside walk for the baker. Allow time to walk from the shop to the river.
- 检查　从早到晚跟随面包师，能看到活动变化与连续的步行过程。

### G122 伙伴也该有自己的打算 / 效用决策 / Utility AI
根据当前需要给可选行动打分，再选出当下更合适的事。
- 中文　让猫头鹰根据困意、好奇心和玩家距离权衡休息、探索与陪伴，当前行动接近完成时降低切换意愿。
- EN　Have the owl weigh rest, exploration and company using sleepiness, curiosity and player distance. Discourage switching near the end of an activity.
- 检查　只改变困意可影响选择，两个选择分数接近时不会反复切换。

### G123 店员别一边说话一边跑去打扫 / 有限状态机 / Finite State Machine
规定角色此刻处于哪种状态，以及何时可以切换。
- 中文　让店员在等客、接待和整理货架间切换，顾客开口时暂停整理，交谈结束后回到未整理的货架。
- EN　Give the clerk waiting, serving and stocking states. Pause stocking when addressed and return to the unfinished shelf once the conversation ends.
- 检查　对话期间店员面向玩家，结束后回到刚才的货架。

### G124 送信碰到没人也得有个办法 / 行为树 / Behavior Tree
把任务拆成有先后和备选关系的条件与行动。
- 中文　让邮差先尝试当面递信，无人应门时查看信箱，信箱已满则把信带回邮局并记录待投。
- EN　Have the courier try a hand delivery, check the mailbox if nobody answers and return the letter to the post office for retry if the box is full.
- 检查　分别测试有人、无人、信箱已满，信件始终只有一份且去向可查。

### G125 居民别总穿花坛抄近路 / 导航网格 / Navigation Mesh
用一片片可通行区域告诉角色哪里能走。
- 中文　为广场烘焙导航网格，排除花坛、水池和围栏，在拱门与台阶处保留连通路径，让居民沿步道绕行。
- EN　Bake a plaza navmesh that excludes planters, ponds and fences while keeping archways and steps connected so residents can follow the paths.
- 检查　从广场四角分别去喷泉旁，居民均能绕开花坛并抵达。

### G126 大家迎面走来时总是撞在一起 / 局部避障 / Local Avoidance
角色根据身边正在移动的人和物实时微调速度或方向。
- 中文　让集市里迎面相遇的居民提前侧移或减速，推车经过窄门时行人先让路，通道空出后继续前进。
- EN　Have residents sidestep or slow down for oncoming traffic. Let pedestrians yield to carts at narrow gates and resume once the way clears.
- 检查　多次安排人和推车在窄门相遇，彼此不会穿透或长期堵住。

### G127 希望伙伴记得我们一起做过的事 / 情景记忆 / Episodic Memory
把具体经历连同人物、地点和时间保存下来，日后按情境回忆。
- 中文　记录玩家与伙伴第一次在河边放灯的经历，再次走到同一座桥时，允许伙伴提起当晚选过的灯色。
- EN　Store the first lantern outing with the companion. On returning to the same bridge, let the companion recall the lantern color chosen that evening.
- 检查　换两种灯色分别存档再读档，回忆与各自经历一致。

### G128 别让全镇的人瞬间都知道秘密 / 角色知识状态 / NPC Knowledge State
每个角色只依据自己见过、听过或得知的事实作出反应。
- 中文　让亲眼看见彩虹的渔夫先聊起此事，面包师只有在听他转述后才知道，远处的园丁仍不知情。
- EN　Let the fisher discuss the rainbow after seeing it. The baker learns only after hearing the story, and the distant gardener remains unaware.
- 检查　在转述前后分别询问三位居民，只有收到消息的人改变回答。

### G129 我和居民熟了以后希望相处方式会变 / 关系系统 / Relationship System
用过往互动影响角色之间的信任、称呼和可参与活动。
- 中文　让玩家通过多次共同照看花圃与园丁建立信任，熟悉后改用昵称问候，并邀请玩家进入育苗室。
- EN　Build trust with the gardener through shared garden work. At higher trust, use a nickname in greetings and invite the player into the nursery.
- 检查　对比初见与熟悉后的存档，称呼和可进入区域都发生变化。

### G130 想看天气自己带动一连串小事 / 涌现玩法 / Emergent Gameplay
让多套独立规则相互影响，产生可由玩家利用的新局面。
- 中文　让雨水积成水洼，水洼吸引青蛙，蛙声引来自然观察员，允许玩家用水壶造出水洼触发同样的连锁反应。
- EN　Let rain form puddles, puddles attract frogs and croaks draw naturalists. Let players start the same chain with a watering can.
- 检查　晴天用水壶也能引发连锁反应，移除水洼会阻止后续青蛙聚集。

### G131 修好的路下次回来还要在 / 世界状态持久化 / World State Persistence
把世界中已发生的改变存下来，重新进入时恢复。
- 中文　保存木桥修复状态、桥头路牌和居民可用路线，玩家离开小镇再读档时，让这三处变化一起恢复。
- EN　Save the repaired bridge, its signpost and the routes available to residents. Restore all three together when the player reloads the town.
- 检查　重启游戏后木桥仍可通行，路牌指向正确，居民会选择新路线。

### G132 离开一阵再回来，小镇也有变化 / 离线进度 / Offline Progression
按离开时长补算允许在玩家缺席时继续的活动。
- 中文　让烘焙和花木生长在离线期间继续，回归时展示完成清单，含玩家选择的剧情等到上线再推进。
- EN　Advance baking and plant growth while the player is away. Summarize completed work on return and pause story decisions until the player is present.
- 检查　离线超过烘焙时间后面包已出炉，剧情仍等待选择，重复登录不会重复领取。
