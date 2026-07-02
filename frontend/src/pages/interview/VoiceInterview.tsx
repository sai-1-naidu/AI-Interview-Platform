import { useEffect, useRef, useState } from "react";
import {
  evaluateVoiceAnswer,
  getVoiceQuestion,
} from "../../services/voiceService";

import nihaaAvatar from "../../assets/images/nihaa.jpg";

import {playVoice} from "../../services/ttsService";
import "./VoiceInterview.css"
import { useNavigate } from "react-router-dom";

declare global {
  interface Window {
    SpeechRecognition: any;
    webkitSpeechRecognition: any;
  }
}



export default function VoiceInterview() {

  const interviewId = Number(
    localStorage.getItem("interviewId")
  );

  const token = localStorage.getItem("token")!;

  

  const [questions, setQuestions] = useState<any[]>([]);
  const [current, setCurrent] = useState(0);

  const [transcript, setTranscript] = useState("");

  const [feedback, setFeedback] = useState<any>(null);

  const [listening, setListening] = useState(false);

  const [showQuestion, setShowQuestion] = useState(false);

  const [nihaaSpeech, setNihaaSpeech] = useState("");

  const [isSpeaking, setIsSpeaking] = useState(false);

  const recognitionRef = useRef<any>(null);
  const speakingRef = useRef(false);

  const navigate = useNavigate();
 

  useEffect(() => {

    loadQuestions();

  }, []);
  

  useEffect(() => {

    if (questions.length == 0) return;

    introduceNihaa();
  }, [questions]);

  useEffect(() => {

    if (questions.length == 0) return;
    if (current > 0) {
        askQuestion();
    }

    
  }, [current]);


  const loadQuestions = async () => {

    const data = await getVoiceQuestion(
      interviewId,
      token
    );

    setQuestions(data);
   
  };

 const askQuestion = async () => {

  if (speakingRef.current) return;

  speakingRef.current = true;

  if (!questions[current]) {
    speakingRef.current = false;
    return;
  }

  const text = questions[current].question_text;

  setShowQuestion(false);
  setNihaaSpeech(text);
  setTranscript("");
  setIsSpeaking(true);

  try {

    await playVoice(text);

  } finally {

    setIsSpeaking(false);
    setShowQuestion(true);

    speakingRef.current = false;

    startListening();

  }
};
  const startListening = () => {

    const SpeechRecognition =
      window.SpeechRecognition ||
      window.webkitSpeechRecognition;

    const recognition =
      new SpeechRecognition();

    recognition.lang = "en-US";

    recognition.interimResults = true;

    recognition.continuous = false;

    recognitionRef.current = recognition;

    let finalTranscript = "";

    recognition.onstart = () => {

      setListening(true);

      setTranscript("");

      setFeedback(null);

    };

    recognition.onresult = (event: any) => {

      finalTranscript = "";

      for (
        let i = event.resultIndex;
        i < event.results.length;
        i++
      ) {

        finalTranscript +=
          event.results[i][0].transcript;

      }

      setTranscript(finalTranscript);

    };

    recognition.onerror = () => {

      setListening(false);

    };

    recognition.onend = async () => {

      setListening(false);

      if (finalTranscript.trim() === "") {

        speakAgain();

        return;

      }

      await evaluate(finalTranscript);

    };

    recognition.start();

  };



  const speakAgain = async () => {

  const text = "I could not hear you. Please answer again.";

  setShowQuestion(false);
  setNihaaSpeech(text);
  setIsSpeaking(true);

  await playVoice(text);

  setIsSpeaking(false);

  startListening();

};


 const evaluate = async (answer: string) => {

  try {

    const response = await evaluateVoiceAnswer(
      {
        interview_id: interviewId,
        question_id: questions[current].id,
        question: questions[current].question_text,
        transcript: answer,
      },
      token
    );

    // Show feedback
    setFeedback(response);

    // Hide question while Nihaa speaks
    setShowQuestion(false);

    const text =
      "Thank you. I have evaluated your answer. Let's move to the next question.";

    setNihaaSpeech(text);

    setIsSpeaking(true);

    // Play ElevenLabs voice
    await playVoice(text);

    setIsSpeaking(false);

    // Go to next question
    nextQuestion();

  } catch (err) {

    console.log(err);

    setIsSpeaking(false);

  }

};
  const nextQuestion = async () => {

    if (current < questions.length - 1) {

        setCurrent(current + 1);

        setTranscript("");

        setFeedback(null);

    } else {

        setShowQuestion(false);

        setNihaaSpeech(
            "Congratulations! You have successfully completed the interview. Generating your final report."
        );

        setIsSpeaking(true);

        await playVoice(
            "Congratulations! You have successfully completed the interview. Generating your final report."
        );

        setIsSpeaking(false);

        navigate("/interview/report");

    }

};
const introduceNihaa = async () => {

  window.speechSynthesis.cancel();

  setIsSpeaking(true);

  const intro =
    "Hello! I am Nihaa, your AI interviewer. Welcome to your technical interview. I will ask you a series of questions. Please answer naturally. Let's begin.";

  setShowQuestion(false);
  setNihaaSpeech(intro);
  setTranscript("");

  try {

    await playVoice(intro);

  } catch (err) {

    console.error(err);

  }

  setIsSpeaking(false);

  await askQuestion();

};
  return (
  <div className="container mt-5">

    <div className="row justify-content-center">

      <div className="col-lg-10">

        <div className="card shadow-lg border-0">

          <div className="card-header bg-primary text-white">

            <h2 className="text-center mb-0">
              🤖 Nihaa AI Interview
            </h2>

          </div>

          <div className="card-body p-5">

            {/* Progress */}

            <div className="progress mb-4" style={{ height: "12px" }}>

              <div
                className="progress-bar progress-bar-striped progress-bar-animated"
                style={{
                  width: questions.length > 0 ? `${((current + 1) / questions.length) * 100}%` : "0%"
                }}
              >
                {current + 1}/{questions.length}
              </div>

            </div>

            {/* Avatar */}

            <div className="text-center">

              <div
                className={`rounded-circle mx-auto shadow-lg ${
                  listening
                    ? "border border-5 border-success"
                    : isSpeaking
                    ? "border border-5 border-primary"
                    : "border border-5 border-secondary"
                }`}
                style={{
                  width: "180px",
                  height: "180px",
                  overflow: "hidden",
                }}
              >

                <img
                  src={nihaaAvatar}
                  alt="Nihaa"
                  className={`w-100 h-100 ${
                    isSpeaking ? "nihaa-speaking" : ""
                  }`}
                  style={{
                    objectFit: "cover"
                  }}
                />

              </div>

              <h3 className="fw-bold mt-3">
                🤖 Nihaa AI Interviewer
              </h3>

              <p
                className={`fw-bold ${
                  isSpeaking
                    ? "text-primary"
                    : listening
                    ? "text-success"
                    : "text-secondary"
                }`}
              >
                {isSpeaking
                  ? "🗣️ Nihaa Speaking..."
                  : listening
                  ? "🎤 Listening..."
                  : "⏳ Preparing..."}
              </p>

              <h5 className="text-muted">
  {questions.length > 0
    ? `Question ${current + 1} of ${questions.length}`
    : "Loading interview..."}
</h5>

            </div>

            {/* Question */}

            {showQuestion ? (

  <div className="alert alert-primary mt-4">

    <h4>{questions[current]?.question_text}</h4>

  </div>

) : nihaaSpeech ? (

  <div className="alert alert-info mt-4">

    <h5>🤖 Nihaa</h5>

    <p>{nihaaSpeech}</p>

  </div>

) : null}

            {/* Listening Animation */}

            {listening && (

              <div className="text-center mt-4">

                <div className="spinner-grow text-danger"></div>

                <div className="spinner-grow text-danger ms-2"></div>

                <div className="spinner-grow text-danger ms-2"></div>

              </div>

            )}

            {/* Transcript */}

            <div className="card mt-5 shadow-sm">

              <div className="card-header">

                🎤 Live Transcript

              </div>

              <div className="card-body">

                <p className="mb-0">

                  {transcript || "Waiting for your answer..."}

                </p>

              </div>

            </div>

            {/* AI Evaluation */}

            {feedback && (

              <div className="card mt-5 border-success shadow">

                <div className="card-header bg-success text-white">

                  🤖 AI Evaluation

                </div>

                <div className="card-body">

                  <div className="row text-center">

                    <div className="col-md-3">

                      <h6>Technical</h6>

                      <h2>{feedback.technical_score}</h2>

                    </div>

                    <div className="col-md-3">

                      <h6>Communication</h6>

                      <h2>{feedback.communication_score}</h2>

                    </div>

                    <div className="col-md-3">

                      <h6>Confidence</h6>

                      <h2>{feedback.confidence_score}</h2>

                    </div>

                    <div className="col-md-3">

                      <h6>Overall</h6>

                      <h2 className="text-success">
                        {feedback.overall_score}
                      </h2>

                    </div>

                  </div>

                  <hr />

                  <h5>✅ Strengths</h5>

                  <div className="alert alert-success">

                    {feedback.strengths}

                  </div>

                  <h5>❌ Weaknesses</h5>

                  <div className="alert alert-danger">

                    {feedback.weaknesses}

                  </div>

                  <h5>🤖 AI Feedback</h5>

                  <div className="alert alert-info">

                    {feedback.feedback}

                  </div>

                </div>

              </div>

            )}

          </div>

        </div>

      </div>

    </div>

  </div>
);
}