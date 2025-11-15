import React from "react";
import RAGChat from "./components/RAGChat";
import EssayGrader from "./components/EssayGrader";
import { Container, Grid } from "@mui/material";
import "./App.css";

function App() {
  return (
    <Container maxWidth="lg" style={{ paddingTop: "20px" }}>
      <h1 style={{ textAlign: "center", marginBottom: "40px" }}>
        EduFusion AI Dashboard
      </h1>
      <Grid container spacing={2}>
        <Grid item xs={12} md={6} size={6}>
          <RAGChat />
        </Grid>
        <Grid item xs={12} md={6} size={6}>
          <EssayGrader />
        </Grid>
      </Grid>
    </Container>
  );
}

export default App;
