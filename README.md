项目简介
本项目使用 Python 结合 OpenCV 计算机视觉库与 cvzone 模块，实现了一个通过摄像头捕捉手部关键点，并用手势直接控制方向的“视觉体感贪吃蛇”小游戏。无需键盘，挥手即可游玩。

效果展示
<img width="1035" height="759" alt="7d404d867f9a4096868cd58e311a752c" src="https://github.com/user-attachments/assets/a98da081-8691-4b92-878c-4462c7918986" />
<img width="1536" height="1347" alt="d85785f2fb2ee22ac72c164ffe7794d3" src="https://github.com/user-attachments/assets/af261003-e2e9-4ab8-a576-1cea12d887dc" />

依赖环境
- opencv-python
- cvzone
- mediapipe
- numpy

核心原理
**滤波 (Filtering) 与平滑去噪**：
   在提取手部特征前，底层算法会对摄像头视频流进行高斯滤波。如果增大滤波核尺寸，画面会变得更平滑，能有效减少环境噪点干扰；但同时也会导致手部边缘变模糊，丢失细节。因此需要选择合适的滤波参数，在去噪和保留边缘之间寻找平衡。
**梯度 (Gradient) 与边缘检测**：
   手部轮廓的提取依赖于图像梯度的变化。梯度的阈值直接决定了边缘提取的敏感度。阈值调低，会提取出背景环境的无意义边缘；阈值调高，则可能导致手部轮廓断裂，无法闭合。
**形态学 (Morphology) 操作**：
  通过形态学的**闭运算**（先膨胀后腐蚀），可以填补手部区域内部的空洞；通过**开运算**（先腐蚀后膨胀），可以消除背景中孤立的噪点。
**轮廓参数与检测置信度 (Confidence)**：
  检测置信度 detectionCon=0.8：调低（如0.5）极容易将背景误认为手；调高（如0.95）则需完全伸展手掌才能识别，影响灵敏度。
  轮廓碰撞参数 cv2.pointPolygonTest：计算蛇头(指尖)与蛇身距离 minDist。代码限制 len(self.points)>15 且 minDist<1 判定死亡，这能有效防止因手指轻微抖动导致的误判。
