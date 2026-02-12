import express from 'express'
import cors from 'cors'
import crypto from 'crypto'
import path from 'path'
const port=4000

const app=express()

app.use(cors())
app.use(express.json())
const PYTHON_API_URL = process.env.PYTHON_API_URL || "http://localhost:9000";

app.use("/Outputs", express.static(path.join(process.cwd(), "Outputs")));


//map for job id:
const jobs=new Map()

app.get("/health",(req,res)=>{res.json({"status":"server running perfectly"})})


app.post('/generate',async (req,res)=>{
  const { title, scene_count } = req.body;
  
  if(!title||!scene_count){
     return res.status(400).json({
      "error":"title and scene_count are required"
    })
  }

  const jobId=crypto.randomUUID()

  jobs.set(jobId,{
    status:'PENDING',
    result: null,
    error: null,
  })

  runJob(jobId,title,scene_count)

  return res.json({job_id:jobId})

})

//JOB STATUS 
app.get("/jobs/:id", (req, res) => {
  const job = jobs.get(req.params.id);

  if (!job) {
    return res.status(404).json({
      error: "Job not found",
    });
  }

  return res.json(job);
});



//BACKGROUND WORKER
async function runJob(jobId, title, scene_count) {
  try {
    // Mark running
    jobs.set(jobId, {
      status: "RUNNING",
      result: null,
      error: null,
    });

    const response = await fetch(`${PYTHON_API_URL}/generate`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ title, scene_count,job_id:jobId }),
    });

    const data = await response.json();

    // Mark completed
    jobs.set(jobId, {
      status: "COMPLETED",
      result: data["video_path"],
      error: null,
    });

  } catch (err) {
    // Mark failed
    jobs.set(jobId, {
      status: "FAILED",
      result: null,
      error: err.message,
    });
  }
}

/*Connection */
app.listen(port,()=>{console.log(`Node backend listening on port ${port}`)})
