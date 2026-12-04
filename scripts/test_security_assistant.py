
from backend.app.database.connection import SessionLocal
from backend.app.agents.security_assistant import (
    get_security_context,
    ask_security_assistant
)


def test_security_assistant():

    db = SessionLocal()

    try:
        print("\n========== DATABASE CONTEXT ==========\n")

        context = get_security_context(db)
        print(context)

        print("\n========== AI ASSISTANT RESPONSE ==========\n")

        question = (
            "Summarize the latest critical security incidents "
            "and recommend defensive investigation steps."
        )

        answer = ask_security_assistant(db, question)

        print(answer)

    except Exception as error:
        print("\nSecurity Assistant test failed.")
        print(type(error).__name__, str(error))

    finally:
        db.close()


if __name__ == "__main__":
    test_security_assistant()
