from pyscript import display, document


def adding_numbers(e):
    first_number = float(document.getElementById('num1').value)
    second_number = float(document.getElementById('num2').value)
    sum = first_number + second_number

    display(
        f'The sum of {first_number} and {second_number} is {sum}',
        target='result')


def subtracting_numbers(e):
    first_number = float(document.getElementById('num1').value)
    second_number = float(document.getElementById('num2').value)
    difference = first_number - second_number

    display(
        f'The difference of {first_number} and {second_number} is {difference}',
        target='result')