
from autograder_utils.Decorators import Weight, Number
from autograder_platform.TestingFramework.Assertions import Assertions
from autograder_platform.config.Config import AutograderConfigurationProvider
from autograder_platform.StudentSubmissionImpl.Python.PythonSubmission import PythonSubmission
from autograder_platform.StudentSubmissionImpl.Python.Runners import PythonRunnerBuilder
from autograder_platform.Executors.Environment import ExecutionEnvironmentBuilder, getResults
from autograder_platform.Executors.Executor import Executor
from typing import List

class NameAgeTests(Assertions):
    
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
    @Weight(3.33)
    def test_sample_execution(self):
        """Example Execution 1"""

        inputs = [
            "Sally",
            "Johnson",
            "18",
        ]

        outputs = [
            "Hello Johnson Sally",
            "In 4 years, you will be 22",
        ]
        self.assertStdio(inputs,outputs)

    @Number(1.2)
    @Weight(3.33)
    def test_Tracy_Camp(self):
        """Tracy Camp"""

        inputs = [
            "Tracy",
            "Camp",
            "19",
        ]

        outputs = [
            "Hello Camp Tracy",
            "In 4 years, you will be 23",
        ]
        self.assertStdio(inputs,outputs)

    @Number(1.3)
    @Weight(3.34)
    def test_Rena_Loving(self):
        """Rena Loving"""

        inputs = [
            "Rena",
            "Loving",
            "17",
        ]

        outputs = [
            "Hello Loving Rena",
            "In 4 years, you will be 21",
        ]
        self.assertStdio(inputs,outputs)
