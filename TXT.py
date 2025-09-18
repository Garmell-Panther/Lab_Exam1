def identify_network(mobile_number):
    # This argument in the code sheet use to identity which number is belong to based from the provided table.
    # Define known network prefixes
    network_prefixes = {
        'SMART': ['0907', '0908', '0909', '0910', '0911', '0912', '0918', '0919', '0920', '0921', '0928', '0929', '0930', '0938', '0939', '0946', '0947', '0948', '0949', '0950', '0961', '0963', '0968', '0969', '0970', '0981', '0989', '0998', '0999'],
        'GLOBE': ['0905', '0906', '0915', '0916', '0917', '0926', '0927', '0935', '0936', '0937', '0945', '0955', '0956', '0965', '0966', '0967', '0975', '0976', '0977', '0978', '0979', '0994', '0995', '0996', '0997'],
        'DITO': ['0991', '0992', '0993'],
        'SUN': ['0922', '0923', '0924', '0925', '0931', '0932', '0933', '0934']
    }

    # In the line of code we have validate input and identify network to distingush and after result.
    # I use the if for the looping to execute the program. 
    # Validate input
    if len(mobile_number) != 11 or not mobile_number.isdigit():
        return " Invalid input. Please enter exactly 11 digits."

    if not mobile_number.startswith("09"):
        return " Invalid format. Mobile number must start with '09'."

    prefix = mobile_number[:4]

    # This is the result of program execution. 
    # Identify network
    for network, prefixes in network_prefixes.items():
        if prefix in prefixes:
            return f" The number belongs to {network} network."

    return "Unknown network prefix."

# Example usage
user_input = input("Enter your 11-digit mobile number: ")
result = identify_network(user_input)
print(result)