import SimpleITK as sitk
import os

def resize_label_image(input_path, output_path, new_size=(256, 256)):
    """
    将标签图像的 x 和 y 维度调整到指定大小。

    :param input_path: 输入的.nii.gz文件路径。
    :param output_path: 输出的.nii.gz文件路径。
    :param new_size: 元组 (new_x, new_y)，指定新的尺寸，z轴保持不变。
    """
    # 读取.nii文件
    image = sitk.ReadImage(input_path)

    # 获取原始图像的尺寸和间距
    original_size = image.GetSize()
    original_spacing = image.GetSpacing()

    # 计算新的尺寸
    new_spacing = (
        original_spacing[0] * (original_size[0] / new_size[0]),
        original_spacing[1] * (original_size[1] / new_size[1]),
        original_spacing[2]  # z轴间距保持不变
    )

    # 配置重采样器
    resampler = sitk.ResampleImageFilter()
    resampler.SetSize((new_size[0], new_size[1], original_size[2]))  # z轴大小不变
    resampler.SetOutputSpacing(new_spacing)
    resampler.SetOutputOrigin(image.GetOrigin())
    resampler.SetOutputDirection(image.GetDirection())
    resampler.SetInterpolator(sitk.sitkNearestNeighbor)  # 使用最近邻插值，避免标签值混合

    # 进行重采样
    resized_image = resampler.Execute(image)

    # 保存重采样后的图像
    sitk.WriteImage(resized_image, output_path)
    print(f"重采样完成，保存至 {output_path}")


# 示例用法
input_folder = "/media/user_gou/1c618aae-7fec-430d-8c2e-05c8b44404ed/zhr_data/4D_Lung_OAR"
output_folder = "/media/user_gou/1c618aae-7fec-430d-8c2e-05c8b44404ed/zhr_data/4D_Lung_OAR_filp"
os.makedirs(output_folder, exist_ok=True)
# 遍历输入文件夹中的所有 NIfTI 文件
for file_name in os.listdir(input_folder):
    if file_name.endswith(".nii") or file_name.endswith(".nii.gz"):  # 只处理 NIfTI 文件
        input_path = os.path.join(input_folder, file_name)
        output_path = os.path.join(output_folder, file_name)
        resize_label_image(input_path, output_path)
