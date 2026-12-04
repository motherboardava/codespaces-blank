
import streamlit as st

def get_word(user_input):
    if len(user_input) != 5:
        st.error("I said FIVE letters!")
        return None
    return user_input


def is_digit(user_input):
    for letter in user_input:
        if not letter.isalpha():
            st.error("nah ur taking the piss, bye")
            return None
    return user_input


def get_right_word(user_input, guess):
    if user_input == guess:
        st.write("✅✅✅✅✅ thanks for playing")
        st.write("shits shittty shit shit shit shit shitttttt")
    else:
        for i in range(len(guess)):
            if user_input[i] in guess:
                if user_input[i] == guess[i]:
                    st.write(f"{user_input[i]} ✅ in the right place")
                else:
                    st.write(f"{user_input[i]} 🟨 not in right place")
            else:
                st.write(f"{user_input[i]} ⬜️ not in todays wordle")

    return user_input


def main():
    st.title("churrrrrrrrr")
    st.write("i have designed a game that has NEVER been designed befour")
    st.write("i like to call it ... ✨WORDLE✨")

    guess = "shits"

    if "previous_guesses" not in st.session_state:
        st.session_state.previous_guesses = []

    if "won" not in st.session_state:
        st.session_state.won = False

    with st.form("wordle"):
        user_input = st.text_input("Enter a 5 letter word:")

        submitted = st.form_submit_button("Guess")

    if submitted and not st.session_state.won:

        check_len = get_word(user_input)

        if check_len is not None:
            check_num = is_digit(check_len)

            if check_num is not None:
                check_word = get_right_word(check_num, guess)

                st.session_state.previous_guesses.append(check_word)

                if check_word == guess:
                    st.session_state.won = True

    for word in st.session_state.previous_guesses:
        st.write(f"Your guess: {word}")

    if st.session_state.won:
        st.success("YOU WONNNNN 🎉")

    if st.button("Play again"):
        st.session_state.previous_guesses = []
        st.session_state.won = False
        st.rerun()


main()
