from facenet_pytorch import MTCNN, InceptionResnetV1
from numpy.typing import NDArray
import torch
from PIL import Image
from torchvision import transforms
from dataclasses import dataclass
import numpy as np


@dataclass
class Face:
    prob: float
    box: NDArray
    embedding: NDArray


if torch.cuda.is_available():
    device = torch.device("cuda")
# elif torch.backends.mps.is_available():     # do not work
#     device = torch.device("mps")
elif hasattr(torch, "xpu") and torch.xpu.is_available():
    device = torch.device("xpu")
else:
    device = torch.device("cpu")


mtcnn = MTCNN(image_size=160, margin=0, min_face_size=20, keep_all=True, device=device)
resnet = InceptionResnetV1(pretrained="vggface2").eval().to(device)

transform = transforms.Compose(
    [
        transforms.Resize((160, 160)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.5, 0.5, 0.5], std=[0.5, 0.5, 0.5]),
    ]
)


def get_faces(img: Image.Image):
    boxes, probs = mtcnn.detect(img, landmarks=False)  # type: ignore

    if boxes is None:
        return []

    faces = []

    for box, prob in zip(boxes, probs):
        box = box.astype(np.float32)
        x1, y1, x2, y2 = box
        face = img.crop((x1, y1, x2, y2))
        face_tensor = transform(face).unsqueeze(0).to(device)  # type: ignore
        with torch.no_grad():
            embedding = resnet(face_tensor).cpu().squeeze(0).numpy()

        faces.append(Face(prob, box, embedding))

    return faces


if __name__ == "__main__":
    img = Image.open("./mer.jpeg")
    print(get_faces(img))
