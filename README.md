# Flask Contact Form with Gmail Integration

This project is a Flask backend application. It is built to handle contact form submissions from websites. When a user submits a form the application sends the details as an email using Gmail SMTP. The process is direct and easy to understand.

The design of the application is simple. The logic is clean and easy to maintain. Every part has a clear purpose. The main goal of this project is reliability so that emails are delivered correctly every time.

## Project Purpose

This application is built to solve one problem  
Handling contact forms for multiple websites  

It helps by  
- Using one backend for many sites  
- Routing emails based on site name  
- Keeping code small and readable  

## What This Application Does

The application performs a clear sequence of actions  

- It receives data from a contact form  
- It validates and sanitizes the input  
- It selects email recipients  
- It sends a styled email  

Key points  
- No database is used  
- No user data is stored  
- Processing happens in memory only  

## Technology Used

This project uses standard Python tools  

Main technologies  
- Python  
- Flask  
- Flask Mail  
- Flask CORS  

Supporting tools  
- HTML templates  
- Gmail SMTP  
- Environment variables (.env)

## Project Structure

The folder layout is minimal  

Files included  
- app.py  
- templates folder  
- index.html  
- .env file  

This keeps deployment simple  

## Application Flow

The request flow follows a fixed path  

Step by step process  
- User opens the website  
- User fills the contact form  
- Form sends POST request  
- Flask receives the data  
- Input is escaped for safety  
- Site name is checked  
- Recipients are selected  
- Email is created  
- Email is sent  

Final result  
- Success response on email sent  
- Error response on failure  

## Email Routing Logic

Email routing depends on site name  

Routing rules  
- Site Name 1 sends email to multiple recipients  
- Site Name 2 sends email to one recipient
- So On...  

This approach allows  
- Centralised backend  
- Easy site expansion  
- No duplicate code  

## Environment Variables Setup (.env)

All sensitive data is stored in env file  

Required variables  
- DEL_EMAIL  
- PASSWORD  
- REC_EMAIL_1  
- REC_EMAIL_2  
- REC_EMAIL_SO_ON...  

Purpose of variables  
- DEL_EMAIL is sender Gmail address  
- PASSWORD is Gmail app password  
- REC_EMAIL values are receiver addresses  

## Gmail Configuration

Gmail setup is mandatory  

Steps required  
- Enable two step verification  
- Create Gmail app password  
- Use app password in env file  

Normal Gmail password will not work  

## Security Considerations

Basic security practices are applied  

Safety measures  
- All input is escaped  
- HTML injection is prevented  
- CORS is enabled  

Data handling  
- No storage  
- No logging of messages  
- Temporary memory usage only  

## Use Cases

This project fits many scenarios  

Common uses  
- Personal portfolio contact form  
- Company enquiry system  
- Multiple client websites  
- Landing page form handling  
