@echo off
echo Running register feature tests...
::behave features/register.feature --no-capture -f=plain

::echo Running login feature tests...
::behave features/login.feature --no-capture -f=plain

::echo Running search feature tests...
::behave features\search.feature --no-capture -f=plain

::cd features
::behave --tags=smoke

echo Test Result with allure reports...
behave -f allure_behave.formatter:AllureFormatter -o Reports/ features
