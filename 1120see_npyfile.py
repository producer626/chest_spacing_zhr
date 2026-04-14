import numpy as np
import matplotlib.pyplot as plt
# import cv2

image = np.load("/media/user_gou/1c618aae-7fec-430d-8c2e-05c8b44404ed/zhr_data/test_data/FDK4D_01_0.npy", encoding='bytes')

print(image.shape)
plt.imshow(image[:,:])
plt.show()
# for i in range(0, image.shape[0]):
#     plt.imshow(image[:,:])
#     # cv2.imwrite("4X_99_" + str(i) + ".png", image[i, :, :])
#     # cv2.imwrite(saveFile, img3)  # 保存图像文件
#     plt.show()
