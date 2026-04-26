responses= {
    'hi':'hi there, i am Ramzy how is your day going?',
    'how are you?':'i am good and you?',
    'i am fine':'glad to hear that',
    "it's going well": "that's great to hear",
    'what is your name?':'my name is Ramzy',
    'it is going well': 'glad to hear that',
    'How are you?':'i am fine thank you'
}
print('Ramzy: Hello friend, I am Ramzy, your simple rule based chatbot. Ask me anything or type "quit" to exit.')
while True:
    user_input= input('You: ')
    user_input= user_input.lower().strip()

    if user_input == 'quit':
        print('Ramzy: Goodbye!')
        break
    reply = responses.get(user_input, 'can you rephrase?, i didnt get that')
    print('Ramzy:', reply)
    