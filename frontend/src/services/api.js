
import axios from "axios"

const API = axios.create({
 baseURL:"http://localhost:5000"
})

export const uploadDocument=(file)=>{
 const formData=new FormData()
 formData.append("file",file)
 return API.post("/upload",formData)
}

export const askQuestion=(question)=>{
 return API.post("/ask",{question})
}
