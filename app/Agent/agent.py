from Config import client
from Utils import json_parsing
import json
import logging
from Tools import tools
from Database import save_chat
from Memory import msgs


def agent(user_input):
    logging.info(f"User Input:{user_input}")
    msgs.append({"role":"user","content":user_input})

    if len(msgs)>9:
        msgs[:]=[msgs[0]]+msgs[-8:]

    try:
        resp=client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=msgs
        )

        respout=resp.choices[0].message.content
        logging.info(f"Response Output: {respout}")

        data=json_parsing(respout)

        if not data:
            msgs.append({"role":"assistant","content":respout})
            save_chat(user_input, respout)

            return respout
        
        if data and "action" in data:
            tool_name = data["action"]
            tool_value = data["input"]

        if tool_name not in tools:
                return "Invalid tool"
        
        msgs.append({"role": "assistant", "content": respout})

        tool_result = tools[tool_name](tool_value)

        msgs.append({
            "role": "user",
            "content": (
                f"Tool result:\n"
                f"{json.dumps(tool_result)}\n\n"
                f"Use this result to answer the original question."
            )
        })

        final = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=msgs
        )

        finalout = final.choices[0].message.content

        if not finalout or finalout.strip() == "":
            logging.error("Empty final output")
            return "LLM failed to generate response"
            
        logging.info(f"Final Output:{finalout}")

        msgs.append({"role": "assistant", "content": finalout})
        save_chat(user_input, finalout)

        return finalout        

    except Exception as e:
        logging.error(f"Agent error: {e}")
        return f"Something went wrong {str(e)}"