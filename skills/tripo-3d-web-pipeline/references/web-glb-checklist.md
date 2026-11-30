# Web GLB 规范化与体积检查清单

每次把生成或下载的 3D 模型放入网页游戏前，按顺序逐项核对：

## 1. 几何与坐标门禁

- **单位与尺度**：与游戏世界一致（常规 `1 unit = 1 m`），全部对象缩放归 `(1, 1, 1)`，旋转归 `(0, 0, 0)`。
- **原点与枢轴**：角色/道具原点落在底部包围盒中心 `(0, 0, 0)` 避免悬空或穿地；旋转部件（炮塔、风车、门扇）原点落在真实转轴。
- **朝向锁定**：记录项目统一前向（例如 Three.js 惯例 `+Z` 或 `-Z`），同一游戏内所有角色与投射物不混用。
- **拓扑清洁**：无倒置法线、无多余内部面、无退化零面积三角面；不需要的隐藏辅助体全部清除。
- **碰撞分离**：复杂展示网格配简化 Box/Capsule/Convex 碰撞代理，不把渲染网格直接送进物理检测。

## 2. 材质与贴图门禁

- **贴图尺寸**：环境小道具 `256–512 px`，主角/地标 `512–1024 px`，绝不为俯视角小物件保留 4K 贴图。
- **色彩空间**：`baseColor` / `emissive` 为 sRGB；`metallicRoughness` / `normal` / `occlusion` 为 Linear。
- **去烘焙阴影**：检查 `baseColor` 是否被生成模型烤死一侧黑影；若有，在 Tripo 重绘开启 delight 或在 Blender/贴图管线压平，把光照还给游戏引擎。
- **共享材质**：同类环境道具尽量合并贴图集或复用材质，避免每件道具多加 2–4 个 Draw Call。

## 3. 骨骼与动画门禁

- **精简关键帧**：移除恒定不变的缩放轨和空骨骼轨。
- **原地循环**：行走/待机/攻击等循环动画剔除水平 Root Motion，位移完全交给玩法状态机控制。
- **帧率与长度**：网页端常规循环动画 `24–30 fps`、`0.6–1.5 s`，首尾姿势无缝闭合。

## 4. 网页包体与性能预算

| 资产类别 | 三角面建议 | 贴图上限 | 压缩后 GLB 上限 |
| --- | ---: | --- | ---: |
| 重复环境小道具（树/石/灯/木箱） | 300–2,000 | `512×512` WebP | `<= 150–200 KB` |
| 主角 / 关键机关 / 地标 | 2,500–8,000 | `1024×1024` WebP | `<= 350–500 KB` |
| 带骨骼与多段动画的英雄/Boss | 4,000–12,000 | `1024×1024` WebP | `<= 500–800 KB` |

## 5. 常用无头压缩流程参考

```bash
# 1) Blender 4.5+ 无头清理并重导出 GLB（由项目脚本归一化原点、尺度、朝向和贴图）
/Applications/Blender.app/Contents/MacOS/Blender --background --python normalize_glb.py -- raw.glb clean.glb

# 2) gltf-transform 压缩（去重、裁剪、贴图降采样转 WebP + Meshopt/Draco 量化）
npx --yes @gltf-transform/cli optimize clean.glb runtime.glb \
  --compress meshopt \
  --texture-compress webp \
  --texture-size 1024
```

> 注：如果运行端使用 Three.js 且选择 `meshopt`，需确认已随包引入 `MeshoptDecoder`；选择 `draco` 则需自托管本地 WASM 解码器，严禁依赖公网 CDN。
