import { useState } from 'react'
import './App.css'
import { useEffect } from 'react';

function App() {
  const [title,settitle]=useState("")
  const [count,setcount]=useState(3)
  const [job_id, setJobId] = useState(null);
 const [status, setStatus] = useState("");
 const [videoUrl,setvideourl] = useState("")

 
useEffect(() => {
  if (!job_id || status === "COMPLETED" || status === "FAILED") return;

  const interval = setInterval(async () => {
    const res = await fetch(`http://localhost:4000/jobs/${job_id}`);
    const data = await res.json();
    setStatus(data.status)
    console.log("JOB RESPONSE FULL:", data);

    if (data.status === "COMPLETED") {
      clearInterval(interval);

      setStatus("COMPLETED");

      const url = `http://localhost:4000/${data.result}`;
      console.log("SETTING VIDEO URL:", url);

      setvideourl(url);
    }

    if (data.status === "FAILED") {
      clearInterval(interval);
      setStatus("FAILED");
    }

  }, 3000);

  return () => clearInterval(interval);

}, [job_id, status]);

  
const handlegenerate=async()=>{

  
  if(!title){
    alert('Please enter title')
  }
  
   setStatus("Submitting job...");
   

  try {
    const response = await fetch("http://localhost:4000/generate", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        title: title,
        scene_count: count,
      }),
    });

    const data = await response.json();
    
    setJobId(data.job_id);
    setStatus("Job submitted");

  } catch (error) {
    console.error(error);
    setStatus("Failed to submit job");
  }
  console.log(title+" "+count)
}



  return (
    <div>
      <h1>AI Video Generator</h1>
      <div>
        <input placeholder='Enter Title' value={title} onChange={(e)=>settitle(e.target.value)}></input>
      </div>
       <div>
       <input value={count} type='number'placeholder='Enter scenes'onChange={(e)=>setcount(Number(e.target.value))}></input>
       </div>
       <button onClick={handlegenerate}>GENERATE</button>
       <p>Status: {status}</p>
       <p>Video url: {videoUrl}</p>
       
        {videoUrl && (<a href={videoUrl}>Video</a>
      )}
    </div>
  )
}

export default App
