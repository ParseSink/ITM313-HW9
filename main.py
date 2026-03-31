# Open the input file for reading
# This uses the specific file mentioned in your assignment [cite: 129]
infile = open("ticket.txt", "r")

# Read the first line
infile.readline()
# Create an empty list to store the prices
prices = []
# Read the first line of data
line = infile.readline()
# Use a while loop to read until the end of the file
while line != "":
    # Split the line into ID and Price
    parts = line.split()
    # Check if the line actually contains data
    if len(parts) == 2:
        # Convert the price string into a float
        price = float(parts[1])
        # Add the price to list
        prices.append(price)
    # Read the next line for the next loop
    line = infile.readline()
# Close the input

# Calculate
num_tickets = len(prices)
max_price = max(prices)
min_price = min(prices)
avg_price = sum(prices) / num_tickets
# Open the output file
outfile = open("output.txt", "w")
# Write the report exactly as shown in the requirements
outfile.write("*******************************************\n")
outfile.write("TICKET REPORT\n")
outfile.write("*******************************************\n")
outfile.write("There are " + str(num_tickets) + " tickets in the database.\n")
outfile.write("The Maximum Ticket price is $" + str(max_price) + ".\n")
outfile.write("The minimum Ticket price is $" + str(min_price) + ".\n")
outfile.write("The average Ticket Price is $" + str(round(avg_price, 2)) + ".\n")
outfile.write("Thank you for using our ticket system!\n")
# Close the output file 
outfile.close()
print("Report has been generated in output.txt")