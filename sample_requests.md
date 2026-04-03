# Sample API Requests (cURL)

Make sure the server is running on `127.0.0.1:8000` before running these examples. Windows PowerShell users might need to use Postman or adjust syntax slightly (`Invoke-RestMethod`), but these are written in standard bash `curl`.

### 1. Login (Get JWT Token)
You need to pass the username and password using x-www-form-urlencoded format.
```bash
TOKEN=$(curl -s -X POST "http://127.0.0.1:8000/auth/login" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=admin&password=admin123" | jq -r .access_token)
     
# Without jq, just copy the access_token string and use it below in the Authorization header.
```

### 2. Create a User (Admin Only)
```bash
curl -X POST "http://127.0.0.1:8000/users/" \
     -H "Authorization: Bearer $TOKEN" \
     -H "Content-Type: application/json" \
     -d '{
           "username": "analyst1",
           "email": "analyst1@example.com",
           "role": "Analyst",
           "password": "securepassword123"
         }'
```

### 3. Create a Financial Record (Admin Only)
```bash
curl -X POST "http://127.0.0.1:8000/records/" \
     -H "Authorization: Bearer $TOKEN" \
     -H "Content-Type: application/json" \
     -d '{
           "amount": 1500.50,
           "type": "Income",
           "category": "Salary",
           "date": "2024-05-15",
           "description": "Monthly Salary"
         }'
```

### 4. Get Records (Viewer, Analyst, Admin)
```bash
curl -X GET "http://127.0.0.1:8000/records/" \
     -H "Authorization: Bearer $TOKEN"
```

*With Query Parameters (Filter by category):*
```bash
curl -X GET "http://127.0.0.1:8000/records/?category=Salary" \
     -H "Authorization: Bearer $TOKEN"
```

### 5. Get Dashboard Summary (Analyst, Admin)
```bash
curl -X GET "http://127.0.0.1:8000/dashboard/summary" \
     -H "Authorization: Bearer $TOKEN"
```

### 6. Expected Validations
If you try to enter an invalid amount (e.g., `-50`):
```bash
curl -X POST "http://127.0.0.1:8000/records/" \
     -H "Authorization: Bearer $TOKEN" \
     -H "Content-Type: application/json" \
     -d '{
           "amount": -50,
           "type": "Expense",
           "category": "Food",
           "date": "2024-05-16"
         }'
         
# Provides a 422 Unprocessable Entity error: "Amount must be greater than zero".
```
