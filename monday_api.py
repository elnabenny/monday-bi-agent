import requests

API_KEY = "eyJhbGciOiJIUzI1NiJ9.eyJ0aWQiOjYzMTAxNDcxOSwiYWFpIjoxMSwidWlkIjoxMDA4MTMwNDQsImlhZCI6IjIwMjYtMDMtMTBUMDY6MzA6MDYuODg4WiIsInBlciI6Im1lOndyaXRlIiwiYWN0aWQiOjM0MTUzNDQ3LCJyZ24iOiJhcHNlMiJ9.U__cz6s5oWHUxDigFCVsZwF7XbvxaxeGtDK9feM75qQ"

url = "https://api.monday.com/v2"

headers = {
    "Authorization": API_KEY
}

def fetch_board(board_id):

    query = f"""
    query {{
      boards(ids: {board_id}) {{
        items_page {{
          items {{
            id
            name
            column_values {{
              column {{
                title
              }}
              text
            }}
          }}
        }}
      }}
    }}
    """

    response = requests.post(
        url,
        json={"query": query},
        headers=headers
    )

    return response.json()