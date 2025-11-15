import React, { useState } from "react";
import { Container, Grid, Button, TextField } from "@mui/material";
import CloudUploadIcon from "@mui/icons-material/CloudUpload";
import { styled } from "@mui/material/styles";
const VisuallyHiddenInput = styled("input")({
  clip: "rect(0 0 0 0)",
  clipPath: "inset(50%)",
  height: 1,
  overflow: "hidden",
  position: "absolute",
  bottom: 0,
  left: 0,
  whiteSpace: "nowrap",
  width: 1,
});
export default function RAGChat() {
  const [pdfFile, setPdfFile] = useState(null);
  const [chatInput, setChatInput] = useState("");
  const [chatHistory, setChatHistory] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleFileUpload = (e) => setPdfFile(e.target.files[0]);

  const handleChatSubmit = async () => {
    if (!chatInput || !pdfFile) return;
    setLoading(true);

    const formData = new FormData();
    formData.append("file", pdfFile);
    formData.append("query", chatInput);

    try {
      const response = await fetch("http://127.0.0.1:8000/api/rag-chat", {
        method: "POST",
        body: formData,
      });
      const data = await response.json();
      setChatHistory([
        ...chatHistory,
        { question: chatInput, answer: data.answer },
      ]);
    } catch (err) {
      console.error("API error:", err);
      setChatHistory([
        ...chatHistory,
        { question: chatInput, answer: "Error connecting to API" },
      ]);
    }

    setChatInput("");
    setLoading(false);
  };

  return (
    <div className="section">
      <Container maxWidth="lg" style={{ paddingTop: "20px" }}>
        <Grid container spacing={3} direction="column">
          <Grid item xs={12} md={6} size={10}>
            <h2>📚 Student Section: </h2>
            <h2>Ask Questions from PDFs</h2>
            <p>
              Upload your course PDF and ask questions to get instant answers.
            </p>
          </Grid>
          <Grid item xs={12} md={6} size={10}>
            <Button
              component="label"
              role={undefined}
              variant="contained"
              tabIndex={-1}
              startIcon={<CloudUploadIcon />}
            >
              Upload file
              <VisuallyHiddenInput
                type="file"
                accept="application/pdf"
                onChange={handleFileUpload}
              />
            </Button>
          </Grid>
          {pdfFile && <p>Selected PDF: {pdfFile.name}</p>}
          <Grid item xs={12} md={6} size={10}>
            <div className="chat-input">
              <TextField
                id="filled-basic"
                label="Ask a question..."
                variant="filled"
                value={chatInput}
                size="Normal"
                onChange={(e) => setChatInput(e.target.value)}
              />
              <Button
                variant="contained"
                sx={{
                  backgroundColor: "#4A70A9",
                  // custom hex color
                }}
                onClick={handleChatSubmit}
                disabled={loading}
              >
                {loading ? "Loading..." : "Send"}
              </Button>
            </div>
          </Grid>
          <Grid item xs={12} md={6} size={10}>
            <div className="chat-history">
              {chatHistory.map((item, idx) => (
                <div key={idx} className="chat-item">
                  <p>
                    <b>Q:</b> {item.question}
                  </p>
                  <p>
                    <b>A:</b> {item.answer}
                  </p>
                </div>
              ))}
            </div>
          </Grid>
        </Grid>
      </Container>
    </div>
  );
}
