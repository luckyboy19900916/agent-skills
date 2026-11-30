---
name: web-game-perf-mobile-opt
description: "Explicit-only web and mobile game performance, streaming budget, and touch ergonomics optimization skill (网页与移动端游戏性能及包体优化): enforces 16.67 ms @60 FPS with 20-30% thermal headroom, simulated phone profiling (3x DPR, 4x CPU throttle, layer isolation), zero-GC hot-path pooling, draw-call batching and instancing, shader warm-up, 144/165 Hz fixed-timestep stability, <= 20 MB CrazyGames mobile boot streaming budgets, and 5-viewport >= 44x44 px touch ergonomics. Use only when the user invokes $web-game-perf-mobile-opt or explicitly asks to profile, optimize FPS, shrink web bundles, or harden mobile/high-refresh browser gameplay; do not activate implicitly."
---

# 网页与移动端游戏性能及包体优化

## 何时用

- 网页游戏新增了 3D 模型、高帧精灵图集、全屏特效或分层音频后，需要压低首屏包体、稳住移动端帧率并消除首帧卡顿。
- 需要解决手机发热掉帧、GC 锯齿卡顿、144/165 Hz 高刷屏物理加速或穿透、触摸按钮过小误触，以及 CrazyGames 等网页门户的加载体积红线。

## 核心原则

1. **先分诊瓶颈，再动第一行优化代码。**
   - 对照 `16.67 ms`（60 FPS）帧预算，先区分是 **CPU 受限**（脚本、物理、GC、Draw Call 提交、状态切换）、**GPU 受限**（过度绘制、片元着色器、像素填充率、阴影/后处理）还是**偶发尖刺**（首次着色器编译、大纹理同步解码、对象暴增）。优化完复测无改善则立刻回滚，不做盲目微优化。
2. **手机端要留 20%–30% 散热余量。**
   - 手机头两分钟跑满 60 FPS、五分钟后热降频掉到 30 FPS 是典型事故。控制设备像素比上限（常见 WebGL/Canvas 封顶 `dpr <= 2`）、减少全屏实时模糊与阴影投射体、持续负载保持裕量。
3. **热路径零分配，首次命中零编译卡顿。**
   - 游戏主循环（`update` / `render`）内禁止每帧 `new` 临时向量、颗粒对象、数组切片与拼接字符串；子弹、粒子、飘字、音效节点全部走预热对象池（Pre-warmed Pool）。
   - WebGL/Three.js 在开局过渡阶段对所有关键材质与特效网格做一次着色器预编译（`renderer.compile` / 离屏首帧预热），消灭第一次放技能或第一次遇 Boss 时的 200 ms 卡死。
4. **物理步长与屏幕刷新率彻底解耦。**
   - 采用固定步长累加器（Fixed Timestep Accumulator，如 `1/60 s`）并钳制单帧最大 `dt`（如 `<= 0.05 s`），切后台回来不爆步、144/165 Hz 显示器下速度与跳跃弧线和 60 Hz 完全一致，高速投射物配 swept/substep 防穿墙。
5. **高规格资产必须配流式首屏预算。**
   - “美术和声音做足”不等于“首屏把所有章节一次塞进主包”。严格保证首次可玩加载满足平台红线（如 CrazyGames 移动端首页 **`<= 20 MB`**）：主入口只加载标题与首章/当前关核心资产，后续章节背景、后续音乐分轨与高阶 3D 模型按需懒加载；WOFF2 字体按实际用字子集化（`<= 160 KB`）；Vite 构建严禁把同一资产既放 `public/` 又做静态 `import` 导致双份打包。

## 流程

1. **建立基线指标（桌面 + 模拟手机）。**
   - 统计构建产物总大小、首屏关键请求总字节、单文件 Top 10、字体体积、重复资源哈希。
   - 在 Playwright / Chrome DevTools 中模拟手机性能画像（高 DPR `2–3×` + `4×` CPU 节流，横竖屏视口），记录启动首帧时间、稳态帧时间 `p50 / p95 / p99`、Draw Calls / 2D Canvas 调用次数与堆内存斜率。
2. **逐层隔离定位最贵渲染项。**
   - 按层临时关闭背景、阴影/后处理、粒子、HUD 重绘或碰撞遍历，测出每一层真实的毫秒开销，优先砍掉占比最高的前 1–2 项。
3. **渲染与 CPU 热路径瘦身。**
   - **2D Canvas**：静态背景与地表离屏缓存不每帧重画；消除逐精灵 `ctx.save()/restore()` 和每帧 `shadowBlur`/`filter: blur()`；合并同状态绘制；做视口外剔除（Culling）。
   - **3D WebGL / Three.js**：同类重复模型上 `InstancedMesh`；共用材质与贴图集；静态光烘焙或减至 `1–2` 盏实时光；动态阴影只给主角与关键交互体开并收敛阴影贴图范围；检查 `geometry / material / texture` 切换场景时正确 `.dispose()` 防显存泄漏。
   - **HUD 与 UI**：事件驱动更新 DOM/文本，数值未变化不写 DOM；隔离静态与高频变化图层。
4. **高刷与移动端人体工学核验。**
   - 跑 `60 Hz` vs `144/165 Hz` 确定性步长一致性测试及高速物体穿透探针。
   - 覆核 5 组主流视口（含手机竖屏 `390×844`、手机横屏 `844×390`、平板、桌面 `1280×800` 与宽屏）：所有可点击控件热区 `>= 44×44 px`、避开刘海与底条安全区、零横向溢出、切后台与旋转屏幕不白屏不断输入。
5. **包体审计与真机交接。**
   - 确认构建后零双份资产、首屏请求低于平台阈值、离线无外部字体/CDN 依赖。
   - 明确声明：模拟器抓 CPU/调用瓶颈很准，但**无法测真实手机 GPU 带宽与 15 分钟持续散热降频**，必须单列真机连续 15 分钟试玩复核项（对比第 1 分钟与第 15 分钟帧率）。

## 输出

- 构建体积与首屏流式加载分解表。
- 模拟手机（高 DPR + `4×` CPU 节流）优化前后 `p50/p95/p99` 帧时间与逐层耗时对照。
- 60 Hz vs 144 Hz 步长一致性、零泄漏检查与 5 视口触控热区验收记录。

## 常见坑

- **只靠桌面顶配浏览器测流畅度**：桌面 GPU 轻松吞下每帧 12 次全屏 `shadowBlur` 和 4K 未压缩 PNG，中端手机直接掉到 18 FPS。
- **不限 `devicePixelRatio`**：部分手机 `DPR = 3` 或 `4`，像素渲染量是 1× 的 9–16 倍，瞬间热降频。
- **切关卡忘记释放 WebGL 资源**：连打 5 关后 iOS Safari WebKit 直接内存超限闪退。
- **用 `public/` 又用 `import` 引用同一音频/模型**：Vite 打包出两份文件，白白吃掉数 MB 预算。

实测与上游依据见 [references/evidence.md](references/evidence.md)。
