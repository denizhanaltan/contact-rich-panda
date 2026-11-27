from torch.utils.tensorboard import SummaryWriter
import random

runs = ["test_a", "test_b"]


for run in runs:

    writer = SummaryWriter(f"runs/{run}")

    for step in range(100):

        value = (1 + (random.random() * 0.05)) / ((step + 1)*2)

        writer.add_scalar("Loss", value, step)

    writer.close()

