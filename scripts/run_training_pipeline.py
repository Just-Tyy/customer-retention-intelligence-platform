"""
Run the complete machine learning pipeline.
"""

from src.models.train import TrainingPipeline


def main():

    pipeline = TrainingPipeline()

    pipeline.run()


if __name__ == "__main__":

    main()