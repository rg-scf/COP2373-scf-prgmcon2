def get_ticket_input():
    '''
    Docstring for get_ticket_input
    Pompts user to enter desired tickets
    No parameters
    No variables used
    Logical steps
        Prompt user input
        Return integer value
    Returns integer value for desired tickets
    '''
    return int(input("Tickets: "))

def purchase_approver(remaining, buyers, wanted):
    '''
    Docstring for purchase_approver
    Checks if desired amount is valid and updates parameters if so
    :param remaining: int, remaining tickets available
    :param buyers: int, total lot ticket transactions
    :param wanted: int, number of tickets user wants
    Variables
    remaining: int, decreased only when valid purchase
    buyers: int, increased only when valid purchase
    wanted: int, number of tickets input
    Logical steps
        Check if wanted is between 1 and 4
        If not valid return unchanged
        Check if wanted exceeds remaining
        If remaining tickets is not enough return unchanged
        If valid subtract wanted from remaining and increase buyers by 1
        Return updated tuple
    Returns new remaining and new buyers
    '''
    # Check if wanted is valid
    if not (1 <= wanted <= 4):
       
        # Invalid purchase
        return (remaining, buyers)
    
    # Check if enough tickets remain
    if wanted > remaining:
    
    # Not enough tickets    
        return (remaining, buyers)
    
    # Valid purchase
    return (remaining - wanted, buyers + 1)

def main():
    '''
    Docstring for main
    Manages ticket purchasing process
    No parameters
    Variables
    remaining: int, tickets left
    buyers: int, total buyers
    desired: int, tickets user wants
    Logical steps
        Initialize remaining to 20 and buyers to 0
        Loop while remaining > 0
            Get user input for desired tickets
            Process purchase and update remaining and buyers
            Print remaining tickets
        Print total buyers after loop ends    
    Returns nothing
    '''
    # Initialize variables
    remaining = 20
    buyers = 0
    
    # Loop until no tickets remain
    while remaining > 0:
    
        # Get user input
        desired = get_ticket_input()
    
        # Process purchase
        (remaining, buyers) = purchase_approver(remaining, buyers, desired)
    
        # Print remaining tickets
        print("Tickets remaining:", remaining)
    
    # Print total buyers
    print("Total buyers:", buyers)

if __name__ == "__main__":
    main()
    