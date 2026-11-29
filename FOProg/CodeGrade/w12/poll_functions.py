def register_vote(votes, option):
    if option in votes:
        votes[option]+=1
        return("Thank you for voting for " + option + "!" , 200)
    else:
        return ("Invalid option" , 400)

def option_result(votes, option):
    if option in votes:
        data = {"option": option , "votes": votes[option]}
        return(data, 200)
    else:
        return({"error": "Unknown option"}, 404)

def results_html(votes):
    result = "<ul>"

    for option in votes:
        count = votes[option]

        if count == 1:
            line = "<li>" + option + ": 1 vote</li>"
        else:
            line = "<li>" + option + ": " + str(count)+ " votes</li>"
        result +=line
    result+= "</ul>"
    return result

def winner(votes):
    winning_option = None
    highest_votes = -1

    for option in votes:
        if votes[option]> highest_votes:
            highest_votes = votes[option]
            winning_option = option
    return winning_option
