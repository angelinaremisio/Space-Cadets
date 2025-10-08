#NOTE: this challenge works for the updated version of the website, https://www.southampton.ac.uk/people/
#NOT https://www.ecs.soton.ac.uk/people
#Codes you can test it with:
    # 5xswt6 - Dr Singh
    # 629j6x - Dr Kaplan
    # 5yls65 - Miss Colmenarejo
    # 5z6q8w - Dr Yu

#import requests library - code won't work if you don't!
import requests

#take user input
web_id = input("Enter website id: ")

error_message = True
while error_message:
    #try to connect, sometimes random disconnects/connection issues happen, simply run again if that's the case
    try:
        #sometimes code likes having a slash at the end and sometimes it doesn't. I don't know its temperamental, prepare for both cases
        try:
            url = "https://www.southampton.ac.uk/people/" + web_id + "/"
        except:
            url = "https://www.southampton.ac.uk/people/" + web_id

        #get html doc of website from url and store it in string
        html = requests.get(url)

        print("Connected, please wait...")
        error_message = False

        written = str(html.text)

        #initialize variables
        i  = 0
        name = ''

        #iterate through string looking for name
        for i in range(len(written)-8):
            if written[i:i+8] == "og:title":
                j = i+19
                while written[j] != "|":
                    name = name + written[j]
                    j += 1
                break
            else:
                continue

        print("Name: " + name)

    except:
        print("Connection Issue, trying again.")
        error_message = True
