from abc import ABC, abstractmethod
import pandas as pd


class DataInspectionStrategy(ABC):
    @abstractmethod
    def inspect(self, df: pd.DataFrame):
        """
        Perform a specific type of data inspection.

        Parameters:
        df (pd.DataFrame): Dataframe to inspect.

        Returns:
        None: Prints the inspection results directly.
        """
        pass

class DataTypesInspection(DataInspectionStrategy):
    def inspect(self, df: pd.DataFrame):
        """
        Inspect the data types and non-null counts of the dataframe.

        Parameters:
        df (pd.DataFrame): Dataframe to inspect.

        Returns:
        None: Prints the inspection results in the console.
        """
        print("\nData Types and Non-null Counts:")
        print(df.info())

class SummaryStatisticsInspection(DataInspectionStrategy):
    def inspect(self, df: pd.DataFrame):
        """
        Inspect the summary statistics of the dataframe.

        Parameters:
        df (pd.DataFrame): Dataframe to inspect.

        Returns:
        None: Prints the inspection results in the console.
        """
        print("\nSummary Statistics (Numerical Features):")
        print(df.describe())
        print("\nSummary Statistics (Categorical Features):")
        print(df.describe(include=["O"]))

class DataInspector:
    def __init__(self, strategy: DataInspectionStrategy):
        """
        Initializes the DataInspector with a specific inspection strategy.

        Parameters:
        strategy (DataInspectionStrategy): The strategy to be used for data inspection.

        Returns:
        None
        """
        self._strategy = strategy

    def set_strategy(self, strategy: DataInspectionStrategy):
        """
        Sets a new inspection strategy for the DataInspector.

        Parameters:
        strategy (DataInspectionStrategy): The new strategy to be used for data inspection.

        Returns:
        None
        """
        self._strategy = strategy

    def inspect(self, df: pd.DataFrame):
        """
        Executes the inspection using the current strategy.

        Parameters:
        df (pd.DataFrame): The dataframe to be inspected.

        Returns:
        None: Executes the current inspection strategy.
        """
        self._strategy.inspect(df)

# Example usage
if __name__ == "__main__":
    # Load the data
    # df = pd.read_csv('../data/your_dataset.csv')

    # Initialize the Data Inspector with a specific strategy
    # inspector = DataInspector(DataTypesInspection())
    # inspector.inspect(df)

    # Change strategy to Summary Statistics and execute
    # inspector.set_strategy(SummaryStatisticsInspection())
    # inspector.inspect(df)
    pass