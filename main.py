"""Entry point for the Business Analyst BRD workflow."""

from agent import business_analyst_agent

if __name__ == "__main__":
    user_input = input("Enter your business problem or requirements: ")
    result = business_analyst_agent(user_input)
    print(result)
