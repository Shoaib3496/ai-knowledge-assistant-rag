
import React,{useState} from "react";
import {askQuestion} from "../services/api";

function ChatInterface(){

 const[question,setQuestion]=useState("");
 const[answer,setAnswer]=useState("");

 const ask=async()=>{
   const res=await askQuestion(question);
   setAnswer(res.data.answer);
 }

 return(
  <div>
   <h3>Ask Question</h3>
   <input value={question} onChange={(e)=>setQuestion(e.target.value)}/>
   <button onClick={ask}>Ask</button>
   <p>{answer}</p>
  </div>
 )
}

export default ChatInterface
