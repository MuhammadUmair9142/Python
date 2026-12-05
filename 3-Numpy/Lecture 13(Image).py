import matplotlib.pyplot as plt
from skimage import io

image = io.imread("3-Numpy/narutoImage.jpg")

print("Image shape:", image.shape)
print("Image type:", image.dtype)

plt.imshow(image)
plt.axis("off")
plt.show()


