import React, { useState } from "react";
import { Container, Grid, Button } from "@mui/material";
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
export default function EssayGrader() {
  const [pdfFile, setPdfFile] = useState(null);
  const [essayResult, setEssayResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleFileUpload = (e) => setPdfFile(e.target.files[0]);

  const handleEssaySubmit = async () => {
    if (!pdfFile) return;
    setLoading(true);

    const formData = new FormData();
    formData.append("file", pdfFile);

    try {
      const response = await fetch("http://127.0.0.1:8000/api/grade-essay", {
        method: "POST",
        body: formData,
      });
      const result = await response.json();
      setEssayResult(result);
    } catch (err) {
      console.error("API error:", err);
      setEssayResult({ error: "Error connecting to API" });
    }

    setLoading(false);
  };

  return (
    <div className="section">
      <Container maxWidth="lg" style={{ paddingTop: "20px" }}>
        <Grid container spacing={0.5} direction="column">
          <Grid item xs={12} md={6} size={10}>
            <h2>📝 Teacher Section: </h2>
            <h2>Essay Grading</h2>
            <p>
              Upload a student essay PDF to automatically generate score and
              feedback.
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
            <Button
              variant="contained"
              sx={{
                backgroundColor: "#4A70A9", // custom hex color
              }}
              onClick={handleEssaySubmit}
              disabled={loading}
            >
              {loading ? "Grading..." : "Generate Score & Feedback"}
            </Button>
          </Grid>
          <Grid item xs={12} md={6} size={10}>
            {essayResult && (
              <pre className="essay-result">
                {JSON.stringify(essayResult, null, 2)}
              </pre>
            )}
          </Grid>
        </Grid>
      </Container>
    </div>
  );
}
