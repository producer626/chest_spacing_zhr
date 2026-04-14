import nibabel as nib
import numpy as np
import os


def adjust_image_orientation(input_path, output_path, target_orientation="LPI"):
    # 加载 .nii.gz 文件
    img = nib.load(input_path)
    img_data = img.get_fdata()  # 获取图像数据，返回一个 numpy 数组
    # 进行左右和前后翻转，使图像内容与 LPI 方向一致
    adjusted_data = np.flip(img_data, axis=(0, 1))  # axis=0 是左右翻转，axis=1 是前后翻转

    # 更新头信息以反映目标方向 (LPI)
    new_affine = img.affine.copy()
    new_affine[0, 0] *= -1  # 反转 x 轴方向
    new_affine[1, 1] *= -1  # 反转 y 轴方向

    # 创建新的 NIfTI 图像对象，并设置新的 affine 和头信息
    adjusted_img = nib.Nifti1Image(adjusted_data, new_affine, img.header)

    # 保存调整后的图像
    nib.save(adjusted_img, output_path)
    print(f"已将图像保存到: {output_path}，并调整为 {target_orientation} 方向")


def batch_adjust_images(input_folder, output_folder, target_orientation="LPI"):
    # 确保输出文件夹存在
    os.makedirs(output_folder, exist_ok=True)

    # 遍历输入文件夹中的所有 .nii.gz 文件
    for filename in os.listdir(input_folder):
        if filename.endswith(".nii.gz"):
            input_path = os.path.join(input_folder, filename)
            # target_file = os.path.join(target_path, filename.replace('.nii.gz', '_oar2.nii.gz'))
            output_path = os.path.join(output_folder, filename)

            # 调整图像方向和内容
            adjust_image_orientation(input_path, output_path, target_orientation=target_orientation)


# 示例用法
input_folder = "/media/user_gou/新加卷/whole_body_segmentator/whole_body_seg/DATA/nnUNet_raw/Dataset107_TotalSegmentator_4Dlung/predict119"  # 原始测试集文件夹路径
output_folder = "/media/user_gou/新加卷/whole_body_segmentator/whole_body_seg/DATA/nnUNet_raw/Dataset107_TotalSegmentator_4Dlung/predict119"  # 保存调整后图像的文件夹路径
# target_path = "/media/user_gou/1c618aae-7fec-430d-8c2e-05c8b44404ed/zhr_data/4D_Lung_OAR_filp"
batch_adjust_images(input_folder, output_folder)
