[README.md](https://github.com/user-attachments/files/29926075/README.md)
##### **We are going and building a service that takes in an User input and outputs the important data present in it or categorizes it.**



**I have written this instuctions page in a way one can follow it line by line and get a basic understanding of all the code and libraies we have used and the processes we had to follow to create our program.**



for this we'll be using the following

\-> **fastAPI** (Web Sever)

\-> **Pydantic** (Checker)

\-> **venv** (Python Sandbox)



##### **1)first we'll make a folder for this project**.



we can make one the normal way by right clicking and clicking new or by using the terminal.



**Creating a folder using the terminal:**

(open a powershell window and enter the following commands)



**1.*cd \~/Desktop***

**2.*mkdir Lattice-Project***

**3.*cd lattice-project***



(If you have created a folder the traditional way by right clicking then we can just cd into it directly)



**1.*cd \~/(where the folder is made)***

**2.*cd lattice-project***



**Now that we have created a desktop folder for the project**



##### **2)Creating a sandbox environment for our project**



before we do this we'll need python installed on our system, you can easily get python from

[Here](https://www.python.org/downloads/).



after we have installed python on our computer lets create a python sandbox to run our project in



**1.*cd lattice-project* (opening the folder in terminal)**

**2.*python -m venv venv* (Installing our virtual environment, you can read more abt venv** [**Here**](https://docs.python.org/3/library/venv.html)**)**

**3.*Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process* (allowing allow script execution for this session)**

**4. *./venv/scripts/Activate.ps1* (activation script for our virtual environment)**



**You should see a green (venv) popup in your CLI, this means it worked and you are in an virtual environment.**



##### **3)Installing our required Applications for the task**



\->[FastAPI](https://fastapi.tiangolo.com/)

\->[Uvicorn](https://uvicorn.dev/)

\->[Pydantic](https://pydantic.dev/)

&#x20;

we'll install these with a pip command right in the terminal, make sure youre still in the venv environment in the project folder in the terminal



**1.*pip install fastapi uvicorn pydantic***



the script will proceed to install our things. but before we do anything with them lets take a brief look at what they do and why we are installing them. **you can click on the hyperlinks at the top to go to their websites and learn more about them.**





**FastAPI-** It is a fast, web framework for building APIs with Python, we'll use this to host a local webserver that logs and answers our things



**Uvicorn-** It bridges the gap between the web and FastAPI by handling low-level networking, HTTP requests, and WebSockets



**Pydantic-** It automatically converts and validates incoming data



After installing the the following libraries we can start to write our python code to build our project.



##### **4)Writing a Webserver**





for writing our code lets utilize an IDE such as VScode,VScodium etc etc



**Lets write a simple web message using python utilizing fastAPI and Pydantic.**



in our IDE lets set it to python and start writing our code

\-> first import from FastAPI and Pydantic

\-> Write a code for a simple "Hello World" message.



**1.*from fastapi import FastAPI***

**2.*from pydantic import BaseModel***

**3.*app = FastAPI()***

**4.*@app.get("/")***

**5.*async def root():***

**6.          *return {"Hello World"}***



now lets out this code in a notepad document in the python environment

in the terminal type



**1.*notepad main.py***



this will create a new .py document that will be used, copy paste our code into it and save it with ctrl+s.



**now in our terminal lets activate the local server and visit it in a webbrowser**, to do this we'll use the command



**1.*uvicorn main:app --reload***



this starts our server and allows us to visit it at **http://127.0.0.1:8000** and it will show you the message printed out.



##### **5)Using Pydantic checking and writing a Usecase**



now that we have created a basic backend server let us now implement pydantic, an error checker that revents our code from crashing when it encounters a problem.



for a basic understanding of pydantic, Pydantic is a data validation and settings management library using Python type hints. Instead of writing endless if/else statements to check if your data is correct, Pydantic handles it automatically.



since we are also learning how to use these tools lets write a code for a simple usecase where we may end into a problem that crashes our script.



lets say we wrote a script of that require grocery store items names in form of strings and their prices in the form of int, if we enter the categories correctly the code runs normally and fine but if we say write twenty instead of 20 in the int feild it will crash the script, lets write a pydantic code to handle and prevent this from happening.



***1.from fastapi import FastAPI***

***2.from pydantic import BaseModel***

***3.app = FastAPI()***

***4.@app.post("/Create-Item")***

***5.async def profile(item\_data: item):***

***6.    return{"status": "Item Created", "data": item\_data}***



this is our previous server creation script that has been modified and made to run for the grocery store usecase,instead of ***@app.get*** we have written ***@app.post*** which sends data to the server, we have also written it to create an user in the brackets as whats in the brackets describe its utility



we have created and defined a function called profile and the arguement *item\_data: item* the incoming packets of data are assigned to the variable called item\_data



now we need to write a pydantic code setting our instructions for checks, we write this above our webserver code so it goes 



***1.from fastapi import FastAPI***

***2.from pydantic import BaseModel***

***3.class item(BaseModel):***

***4.      item name: str***

***5.      item price: int***

***6.app = FastAPI()***

***7.@app.post("/Create-Item")***

***8.async def profile(item\_data: item):***

***9.      return{"item\_name": create\_item.item\_name,"item\_price":create\_item.item\_price}***



Here we have created a class called item with basemodel and have defined our required parameters, item name as a string type and the price as an integer type.



now running this server and visiting **http://127.0.0.1:8000/docs**

Click on the new green POST /create-user route.

Hit Try it out, fill in a name and price, and hit Execute.



Once you see the successful response, try intentionally entering text (like "twenty") into the age box and hit execute again. Watch how Pydantic instantly blocks it without crashing your script



**With this we have tackled creating and hosting a webserver using FastAPI and using Pydantic to handle errors.** 



**we can consider this as the first half of what we're doing done.**



##### **6)Installing a local model to run our project**



we can easily install and run local models on our devices using a client called [Ollama](https://ollama.com/).

you can easily find the install procedure on the front page of their website



we can just do it in a terminal window running the command 



***irm https://ollama.com/install.ps1 | iex***



and after its installed lets install an easy to run local model like llama3.2, for our application this model is enough and gets the job done while not taxing the system.



we can install and run llama3.2 just by typing



***1.ollama run llama3.2***



this will install the model and run it locally, we can exit its chat by typing /bye 

now we'll use this model to fulfill our needs



we will also install the Ollama python library required to allow our python code to access our AI model, we can do this by running the command in our python sandbox terminal



1. ***pip install ollama***



##### **7)Writing the AI Endpoint**



now that we have installed an local model lets write the code that takes our input, feeds it to our model and takes out the critical information 



We are going to write a new route called **/extract-item**. This route will take a messy string of text typed by a user, hand it to Llama 3.2 , force the AI to extract data matching our strict Pydantic item rules , and use a while loop to catch any formatting mistakes it makes automatically



1. ***from fastapi import FastAPI***
2. ***from pydantic import BaseModel, ValidationError***
3. ***import ollama***
4. ***class item(BaseModel):***
5. &#x20;     ***item\_name: str***
6. &#x20;     ***item\_price: int***
7. ***app = FastAPI()***
8. ***@app.post("/create-item")***
9. ***async def create\_item(item\_data: item):***
10. &#x20;    ***return{"status":"item created", "item's data": item\_data}***
11. ***@app.post("/extract\_item")***
12. ***async def extract\_item(text: str):***
13. ***max\_retries = 3*** 
14. ***attempts = 0*** 
15. ***feedback = ""***
16. ***while attempts<max\_retries:***
17. ***prompt = f"extract the item and its price from this text: {text}"***
18. ***if feedback:***
19. &#x20;  ***prompt += f"\\n\\n correction from previous failed attempt: {feedback}***
20. ***try:***
21. &#x20;  ***response = ollama.chat(model = 'llama3.2', messages= \[{'role':'user', 'content':prompt}],format= item.model\_json\_schema())***
22. ***raw\_ai\_text = response\['message']\['content']***
23. ***validated\_item = item.model\_validate\_json(raw\_ai\_text)***
24. ***return{"status":"success", "attempt": attempts + 1,"data"; validated\_item}***
25. ***except ValidationError as e:***
26. &#x20;      ***attempts += 1***
27. &#x20;      ***feedback = f"Your last output failed our pydantic validation check with error: {e}"***
28. &#x20;      ***print(f"Attempt {attempts} failed. Retrying")***
29. ***return {"status": "Failure", "message": "The AI failed to format the data correctly after 3 attempts."}***



what have we written here and how each part of it works? here's how



**from pydantic import ValidationError:** We import this specific class so our code has an explicitly named net ready to catch data blueprint configuration crashes.



**format = item.model\_json\_schema():** This generates a raw structural contract from our Pydantic class definitions. It passes this contract to the local AI engine, completely banning the model from talking in standard chat sentences and forcing it to emit a strict JSON block instead.



**raw\_ai\_text = response\['message']\['content']:** Local models return a heavy multi-layered Python tracking dictionary containing speed metrics and system configurations. This command drills directly down into the structure to extract just the exact text data string returned by the model.



**validated\_item = item.model\_validate\_json(raw\_ai\_text):** This triggers the actual verification gate. Pydantic reads the string, checks if item\_name is present as text, and enforces that item\_price is a valid whole integer number.



**except ValidationError as e::** The safety catch trapdoor. If the model failed to shape the data properly on a try, the validation engine flags it here. The script safely halts the crash, tracks the current try value, and saves Pydantic's exact error analysis into our feedback variable so the model knows how to self-correct during the next cycle loop.





now lets verify our program



##### **8)Program Verification**





Go back to your active PowerShell window with venv and restart the server with 



1. ***uvicorn main:app --reload***



Click to expand the new green POST /extract-item endpoint block and click the Try it out button.



In the text field box, enter a messy normal sentence, forexample "this is a cheddar cheesewheel and it costed me 10,000 rupees"



and click the execute buttom



we'll see down it says what we need, the item name as cheddar cheesewheel and its price as 10,000

we can also write "this is a cheddar cheesewheel and it costed me ten thousand rupees"

and it will still give us the same output despite "ten thousand" being a string 



now try writing a similar program like this but that takes a persons name and age and displays it or something more complex like taking a situation and categorizing it based on its severity.



















