from autograder_utils.Decorators import Weight, Number
from autograder_platform.TestingFramework.Assertions import Assertions
from autograder_platform.config.Config import AutograderConfigurationProvider
from autograder_platform.StudentSubmissionImpl.Python.PythonSubmission import PythonSubmission
from autograder_platform.StudentSubmissionImpl.Python.Runners import PythonRunnerBuilder
from autograder_platform.Executors.Environment import ExecutionEnvironmentBuilder, getResults
from autograder_platform.Executors.Executor import Executor
from typing import List

class TestRectangularConundrum(Assertions):

    @classmethod
    def setUpClass(cls):
        cls.config = AutograderConfigurationProvider.get()

        cls.submission = PythonSubmission()\
            .setSubmissionRoot(cls.config.config.student_submission_directory)\
            .load()\
            .build()\
            .validate()

    def setUp(self):
        self.environmentBuilder = ExecutionEnvironmentBuilder()\
            .setTimeout(5)

    def assertStdio(self, inputs: List[str], expectedOutputs: List[str]):
        environment = self.environmentBuilder\
            .setStdin(inputs)\
            .build()

        runner = PythonRunnerBuilder(self.submission)\
            .setEntrypoint(module=True)\
            .build()

        Executor.execute(environment, runner)

        actualOutput = getResults(environment).stdout

        self.assertCorrectNumberOfOutputLines(expectedOutputs, actualOutput)

        self.assertEqual(expectedOutputs, actualOutput)

    @Number(1.1)
    @Weight(1.25)
    def test_sample_execution(self):
        """Example Execution 1"""

        inputs = [
            "45",
        ]

        outputs = [
            "1139.1",
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.2)
    @Weight(1.25)
    def test_smaller_number_1(self):
        """Smaller Number 1"""

        inputs = [
            "23",
        ]

        outputs = [
            "297.6",
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.3)
    @Weight(1.25)
    def test_larger_number_1(self):
        """Larger Number 1"""

        inputs = [
            "7865",
        ]

        outputs = [
            "34795251.6",
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.4)
    @Weight(1.25)
    def test_very_small_number_1(self):
        """Very Small Number 1"""

        inputs = [
            "1",
        ]

        outputs = [
            "0.6",
        ]

        self.assertStdio(inputs, outputs)


    @Number(1.5)
    @Weight(1.25)
    def test_very_large_number_1(self):
        """Very Large Number 1"""

        inputs = [
            "234958",
        ]

        outputs = [
            "31052959742.2",
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.6)
    @Weight(1.25)
    def test_smaller_number_2(self):
        """Smaller Number 2"""

        inputs = [
            "7",
        ]

        outputs = [
            "27.6",
        ]

        self.assertStdio(inputs, outputs)

    @Number(1.7)
    @Weight(1.25)
    def test_larger_number_2(self):
        """Larger Number 2"""

        inputs = [
            "2534",
        ]

        outputs = [
            "3611900.2",
        ]

        self.assertStdio(inputs, outputs)
    
    @Number(1.8)
    @Weight(1.25)
    def test_smaller_number_3(self):
        """Smaller Number 3"""

        inputs = [
            "11",
        ]

        outputs = [
            "68.1",
        ]

        self.assertStdio(inputs, outputs)

