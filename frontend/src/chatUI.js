//import React, { useState } from 'react';
//import axios from 'axios';
//
//export default function ChatUI() {
//  const [messages, setMessages] = useState([]);
//  const [input, setInput] = useState('');
//
//  const sendMessage = async () => {
//    if (!input.trim()) return;
//    const newMessages = [...messages, { sender: 'user', text: input }];
//    setMessages(newMessages);
//    setInput('');
//
//    const response = await axios.post('http://localhost:8000/chat', { message: input });
//    setMessages([...newMessages, { sender: 'bot', text: response.data.reply }]);
//  };
//
//  return (
//    <div style={styles.container}>
//      <div style={styles.chatBox}>
//        {messages.map((msg, idx) => (
//          <div key={idx} style={{...styles.message, alignSelf: msg.sender === 'user' ? 'flex-end' : 'flex-start'}}>
//            <b>{msg.sender === 'user' ? 'You' : 'Bot'}:</b> {msg.text}
//          </div>
//        ))}
//      </div>
//      <div style={styles.inputBox}>
//        <input
//          value={input}
//          onChange={e => setInput(e.target.value)}
//          onKeyDown={e => e.key === 'Enter' && sendMessage()}
//          style={styles.input}
//        />
//        <button onClick={sendMessage} style={styles.button}>Send</button>
//      </div>
//    </div>
//  );
//}
//
//const styles = {
//  container: { maxWidth: 600, margin: '0 auto', padding: 20, fontFamily: 'sans-serif' },
//  chatBox: { border: '1px solid #ccc', padding: 10, height: 400, overflowY: 'scroll', display: 'flex', flexDirection: 'column' },
//  message: { margin: 5, padding: 8, background: '#f1f1f1', borderRadius: 5 },
//  inputBox: { marginTop: 10, display: 'flex' },
//  input: { flex: 1, padding: 10 },
//  button: { padding: '10px 20px', marginLeft: 10 }
//};
import React, { useState, useRef, useEffect } from 'react';
import axios from 'axios';

export default function ChatUI() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const chatEndRef = useRef(null);

  const scrollToBottom = () => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const sendMessage = async () => {
    const trimmed = input.trim();
    if (!trimmed) return;

    const newMessages = [...messages, { sender: 'user', text: trimmed }];
    setMessages(newMessages);
    setInput('');

    try {
      const response = await axios.post('http://localhost:8000/chat', { message: trimmed });
      const reply = response.data.response || 'Sorry, I couldn’t understand that.';
      setMessages([...newMessages, { sender: 'bot', text: reply }]);
    } catch (err) {
      console.error('Error sending message:', err);
      setMessages([...newMessages, { sender: 'bot', text: 'Oops! Server error. Please try again.' }]);
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  return (
    <div style={styles.container}>
      <h2 style={styles.title}>💬 Job Finder Chat Assistant</h2>
      <div style={styles.chatBox}>
        {messages.map((msg, idx) => (
          <div
            key={idx}
            style={{
              ...styles.message,
              alignSelf: msg.sender === 'user' ? 'flex-end' : 'flex-start',
              backgroundColor: msg.sender === 'user' ? '#DCF8C6' : '#F1F0F0',
              borderTopLeftRadius: msg.sender === 'user' ? 10 : 0,
              borderTopRightRadius: msg.sender === 'user' ? 0 : 10,
            }}
          >
            <span style={{ fontSize: 14, color: '#555' }}>
              {msg.sender === 'user' ? 'You' : 'Bot'}:
            </span>
            <div style={{ whiteSpace: 'pre-wrap', marginTop: 4 }}>{msg.text}</div>
          </div>
        ))}
        <div ref={chatEndRef} />
      </div>

      <div style={styles.inputBox}>
        <textarea
          rows={1}
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="Type your message here..."
          style={styles.input}
        />
        <button onClick={sendMessage} style={styles.button}>Send</button>
      </div>
    </div>
  );
}

const styles = {
  container: {
    maxWidth: 600,
    margin: '0 auto',
    padding: 20,
    fontFamily: 'Arial, sans-serif',
    display: 'flex',
    flexDirection: 'column',
    height: '100vh',
  },
  title: {
    textAlign: 'center',
    color: '#333',
    marginBottom: 10,
  },
  chatBox: {
    flex: 1,
    border: '1px solid #ccc',
    borderRadius: 10,
    padding: 10,
    backgroundColor: '#fff',
    overflowY: 'auto',
    display: 'flex',
    flexDirection: 'column',
  },
  message: {
    maxWidth: '80%',
    padding: 10,
    margin: '6px 0',
    borderRadius: 10,
    fontSize: 15,
    lineHeight: 1.4,
    wordBreak: 'break-word',
    boxShadow: '0 1px 2px rgba(0,0,0,0.1)',
  },
  inputBox: {
    display: 'flex',
    marginTop: 10,
    gap: 10,
  },
  input: {
    flex: 1,
    padding: 10,
    borderRadius: 8,
    border: '1px solid #ccc',
    resize: 'none',
    fontSize: 14,
  },
  button: {
    padding: '10px 20px',
    backgroundColor: '#007bff',
    border: 'none',
    borderRadius: 8,
    color: '#fff',
    fontWeight: 'bold',
    cursor: 'pointer',
  },
};
