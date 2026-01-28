#Breach Bot Starter Code
breachYear= 2017 

#Greets user
print("Hello! I'm Breach Bot.")
userName = input("What is your name?  ") #removed \n due to a glitch in the console
print("Nice to meet you " + userName)

#Recounts start of Breach
todaysYear = input("What year is it?\n")
timePassed = int(todaysYear) - breachYear
print("Wow! That means it has been "+ str(timePassed)+" years since Hong Kong Registration and Electoral Office data breach! \n")

#Introduces Breach
print("Would you like to learn about the Hong Kong Registration and Electoral Office data 2017 breach  ?")
giveInfo = input("Type 'yes' or 'no'\n")

#Explains Breach
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) breach details, (b) organization's response, (c) organization's response\n")
  topic = input()
  
  if topic.lower() == "a":
    print("In Hong Kong, two laptops containing personal details of 3.7 million voters were stolen from a locked room after an election. The data included names, addresses, and ID numbers, raising major privacy concerns.\n")
  
  elif topic.lower() == "b":
    print("The REO reported the theft to police, apologized to the public, and promised to strengthen data protection measures. They also asked citizens to be alert for identity fraud.\n")
  
  elif topic.lower() == "c":
      break
  
  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.\n")

#Introduces my take
print("\nI'm excited to share my perspective with you. Are you ready to hear my take?\n")
giveInfo = input("Type 'yes' or 'no'\n")

#Explains Breach
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) relation to CIA Triad, (b) my reaction, (c) my advice, or (d) none\n")
  topic = input()

  if topic.lower() == "a":
    print("This breach clearly impacted confidentiality. The personal info of millions of voters was not kept private or secure. \n This breach mainly affected confidentiality, as sensitive voter data was exposed and could be misused if it ends up in the wrong hands.\n")

  elif topic.lower() == "b":
    print("We disagree with the organization’s response because they waited until after the laptops were stolen to think about better security. Sensitive voter information should never have been stored unencrypted or left in a place that could be broken into. While they did report it and apologized, stronger precautions should have been in place from the start.\n")

  elif topic.lower() == "c":
    print("I would convince victims to take action by explaining how stolen personal data can lead to identity theft and fraud. I’d tell them it’s important to be proactive. \nMy advice would be to keep a close eye on their mail and online accounts, report anything suspicious, and consider contacting authorities or credit agencies to protect their identity.\n")
    
  elif topic.lower() == "d":
          break
  

  else:
    print("Sorry, I didn't catch that. Choose one of the options listed. \n")


#Chatbot ends conversation
print("Thanks for chatting with me, and I hope you learned something new!")
