import argparse
import nibabel as nib
import numpy as np
import matplotlib.pyplot as plt
from skimage import measure
from mpl_toolkits.mplot3d.art3d import Poly3DCollection


def visualize_3d(mask_path, output_path):
    mask_img = nib.load(mask_path)
    mask = mask_img.get_fdata()

    binary_mask = mask > 0.5

    if np.sum(binary_mask) == 0:
        print("Maske içinde nodül bulunamadı.")
        return

    verts, faces, normals, values = measure.marching_cubes(binary_mask.astype(np.float32), level=0.5)

    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111, projection="3d")

    mesh = Poly3DCollection(verts[faces], alpha=0.7)
    ax.add_collection3d(mesh)

    ax.set_xlim(0, binary_mask.shape[0])
    ax.set_ylim(0, binary_mask.shape[1])
    ax.set_zlim(0, binary_mask.shape[2])

    ax.set_xlabel("Z")
    ax.set_ylabel("Y")
    ax.set_zlabel("X")
    ax.set_title("3D Lung Nodule Digital Twin Model")

    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close()

    print(f"3D model görseli oluşturuldu: {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mask", required=True)
    parser.add_argument("--output", default="nodule_3d_model.png")
    args = parser.parse_args()

    visualize_3d(args.mask, args.output)
