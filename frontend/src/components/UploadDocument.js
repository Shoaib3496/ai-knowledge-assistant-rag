
import React from "react";
import {uploadDocument} from "../services/api";

function UploadDocument(){

 const handleUpload = async (e)=>{
   const file=e.target.files[0];
   await uploadDocument(file);
   alert("Document Uploaded");
 }

 return(
  <div>
   <h3>Upload Document</h3>
   <input type="file" onChange={handleUpload}/>
  </div>
 )
}

export default UploadDocument
