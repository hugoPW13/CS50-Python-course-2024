def main():
    ...
    """
    floating point values
    formatted to one decimal place
    user input = x_y_z
    x = integrer
    y = operation
    z = integrer

    """

    x,y,z = input("Expression: ").split(" ")

    n_x = float(x)
    n_z = float(z)

    match y:
        case "+":
            print(round(n_x + n_z, 1))
        case "-":
            print(round(n_x - n_z, 1))
        case "*":
            print(round(n_x * n_z, 1))
        case "/":
            print(round(n_x / n_z, 1))
        case _:
            print("Not valid :(")

main()
