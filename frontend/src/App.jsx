import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { useState, useEffect } from "react";
import {
  Send,
  Bot,
  User,
  Plus,
  MessageCircle,
  ShieldCheck,
  FileText,
  LoaderCircle,
  Landmark,
  Sparkles,
  Trash2
} from "lucide-react";

const API_URL = "http://127.0.0.1:8000/api/conversations";

const suggestions = [
  "What are the eligibility criteria for personal loans?",
  "What are the KYC requirements?",
  "Explain fixed deposit benefits.",
  "How can I check my payment status?"
];

function App() {
  const [messages, setMessages] = useState([]);
  const [conversations, setConversations] = useState([]);
  const [selectedConversationId, setSelectedConversationId] = useState(null);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [historyLoading, setHistoryLoading] = useState(false);

  // Load all conversations
  const fetchConversations = async () => {
    try {
      const response = await fetch(`${API_URL}/`);

      if (!response.ok) {
        throw new Error("Unable to load conversations");
      }

      const data = await response.json();
      setConversations(data);

      return data;
    } catch (error) {
      console.error("Conversation loading error:", error);
      return [];
    }
  };

  // Load one conversation with messages
  const loadConversation = async (conversationId) => {
    setHistoryLoading(true);

    try {
      const response = await fetch(`${API_URL}/${conversationId}`);

      if (!response.ok) {
        throw new Error("Unable to load chat history");
      }

      const data = await response.json();

      setSelectedConversationId(data.id);
      setMessages(data.messages || []);
      setQuestion("");

    } catch (error) {
      console.error("Chat history error:", error);
      alert(error.message);
    } finally {
      setHistoryLoading(false);
    }
  };

  // Initialize application
  useEffect(() => {
    const initializeApp = async () => {
      const data = await fetchConversations();

      if (data.length > 0) {
        await loadConversation(data[0].id);
      }
    };

    initializeApp();
  }, []);

  // Create new conversation
  const newChat = async () => {
    try {
      const response = await fetch(`${API_URL}/`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          customer_id: "CUST001",
          title: "New Conversation"
        })
      });

      if (!response.ok) {
        throw new Error("Unable to create conversation");
      }

      const data = await response.json();

      setSelectedConversationId(data.id);
      setMessages([]);
      setQuestion("");

      await fetchConversations();

    } catch (error) {
      console.error("New conversation error:", error);
      alert(error.message);
    }
  };

  // Send message to RAG chatbot
  const sendMessage = async (text = question) => {
    const userQuestion = text.trim();

    if (!userQuestion || loading || historyLoading) return;

    setLoading(true);

    setMessages(prev => [
      ...prev,
      {
        role: "user",
        content: userQuestion
      }
    ]);

    setQuestion("");

    try {
      let conversationId = selectedConversationId;

      // Create conversation if none is selected
      if (!conversationId) {
        const createResponse = await fetch(`${API_URL}/`, {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            customer_id: "CUST001",
            title: "New Conversation"
          })
        });

        if (!createResponse.ok) {
          throw new Error("Unable to create conversation");
        }

        const newConversation = await createResponse.json();

        conversationId = newConversation.id;
        setSelectedConversationId(conversationId);
      }

      // Call conversation-aware chat endpoint
      const response = await fetch(
        `${API_URL}/${conversationId}/chat`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            content: userQuestion
          })
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Unable to get an answer");
      }

      // Display assistant response
      setMessages(prev => [
        ...prev,
        {
          id: data.assistant_message_id,
          conversation_id: conversationId,
          role: "assistant",
          content: data.answer,
          sources: data.sources || []
        }
      ]);

      // Refresh sidebar
      await fetchConversations();

    } catch (error) {
      setMessages(prev => [
        ...prev,
        {
          role: "assistant",
          content: `Sorry, something went wrong: ${error.message}`,
          sources: []
        }
      ]);
    } finally {
      setLoading(false);
    }
  };

  // Delete conversation
  const deleteConversation = async (conversationId) => {
    const confirmed = window.confirm(
      "Are you sure you want to delete this conversation?"
    );

    if (!confirmed) return;

    try {
      const response = await fetch(
        `${API_URL}/${conversationId}`,
        {
          method: "DELETE"
        }
      );

      if (!response.ok) {
        throw new Error("Unable to delete conversation");
      }

      // Remove deleted conversation from sidebar
      const remainingConversations = conversations.filter(
        item => item.id !== conversationId
      );

      setConversations(remainingConversations);

      // If the currently selected conversation is deleted
      if (selectedConversationId === conversationId) {
        setMessages([]);
        setSelectedConversationId(null);
        setQuestion("");

        // Open another conversation if available
        if (remainingConversations.length > 0) {
          await loadConversation(remainingConversations[0].id);
        }
      }

    } catch (error) {
      console.error("Delete conversation error:", error);
      alert(error.message);
    }
  };

  return (
    <div className="min-h-screen flex bg-slate-50 text-slate-800">

      {/* Sidebar */}
      <aside className="hidden md:flex w-72 bg-[#101c35] text-white p-5 flex-col shrink-0">

        {/* Logo */}
        <div className="flex items-center gap-3 mb-10">
          <div className="bg-blue-500 p-2 rounded-xl">
            <Landmark size={25} />
          </div>

          <div>
            <h1 className="text-xl font-bold">FinBase AI</h1>
            <p className="text-xs text-blue-200">
              Smart Banking Assistant
            </p>
          </div>
        </div>

        {/* New Conversation */}
        <button
          onClick={newChat}
          disabled={loading || historyLoading}
          className="flex items-center gap-3 border border-slate-600 rounded-xl p-3 hover:bg-slate-700 transition disabled:opacity-50"
        >
          <Plus size={19} />
          New Conversation
        </button>

        {/* Conversation History */}
        <div className="mt-8 flex-1 overflow-y-auto">

          <p className="text-xs uppercase text-slate-400 mb-4">
            Your Conversations
          </p>

          {conversations.length === 0 && (
            <p className="text-xs text-slate-400">
              No conversations yet.
            </p>
          )}

          {conversations.map((conversation) => (
            <div
              key={conversation.id}
              className={`flex items-center gap-2 mb-2 p-3 rounded-xl transition ${
                selectedConversationId === conversation.id
                  ? "bg-slate-700"
                  : "hover:bg-slate-800"
              }`}
            >
              {/* Select Conversation */}
              <button
                onClick={() => loadConversation(conversation.id)}
                disabled={loading || historyLoading}
                className="flex-1 flex items-center gap-3 text-left min-w-0 disabled:opacity-50"
              >
                <MessageCircle size={18} className="shrink-0" />

                <span className="text-sm truncate">
                  {conversation.title}
                </span>
              </button>

              {/* Delete Conversation */}
              <button
                onClick={() => deleteConversation(conversation.id)}
                disabled={loading || historyLoading}
                title="Delete conversation"
                className="text-slate-400 hover:text-red-400 p-1 transition disabled:opacity-50"
              >
                <Trash2 size={16} />
              </button>
            </div>
          ))}

        </div>

        {/* Security Information */}
        <div className="mt-5 bg-slate-800 rounded-xl p-4">

          <div className="flex items-center gap-2 text-green-400 mb-2">
            <ShieldCheck size={18} />

            <span className="text-sm font-semibold">
              Secure Support
            </span>
          </div>

          <p className="text-xs text-slate-300 leading-5">
            Never share your password, OTP or PIN with anyone.
          </p>

        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 flex flex-col min-h-screen min-w-0">

        {/* Header */}
        <header className="bg-white border-b border-slate-200 px-5 md:px-10 py-5 flex justify-between items-center">

          <div>
            <h2 className="text-lg font-bold">
              Customer Support
            </h2>

            <p className="text-xs text-slate-500">
              Your intelligent banking assistant
            </p>
          </div>

          <div className="flex items-center gap-2 text-green-600 text-sm">
            <span className="w-2 h-2 bg-green-500 rounded-full"></span>
            AI Assistant
          </div>

        </header>

        {/* Chat Area */}
        <section className="flex-1 overflow-y-auto px-4 md:px-10 py-8">

          {historyLoading ? (

            <div className="flex justify-center items-center h-full">
              <LoaderCircle
                className="animate-spin text-blue-600"
                size={30}
              />
            </div>

          ) : messages.length === 0 ? (

            <div className="max-w-3xl mx-auto mt-8 md:mt-16">

              <div className="text-center mb-10">

                <div className="inline-flex p-4 bg-blue-100 text-blue-600 rounded-2xl mb-5">
                  <Sparkles size={35} />
                </div>

                <h1 className="text-3xl md:text-4xl font-bold text-slate-900 mb-3">
                  Welcome to FinBase AI
                </h1>

                <p className="text-slate-500">
                  How can I help you with your banking needs today?
                </p>

              </div>

              {/* Suggested Questions */}
              <div className="grid sm:grid-cols-2 gap-4">

                {suggestions.map((item, index) => (
                  <button
                    key={index}
                    onClick={() => sendMessage(item)}
                    disabled={loading}
                    className="text-left bg-white border border-slate-200 rounded-xl p-5 hover:border-blue-400 hover:shadow-md transition disabled:opacity-50"
                  >
                    <MessageCircle
                      className="text-blue-500 mb-3"
                      size={22}
                    />

                    <p className="text-sm font-medium">
                      {item}
                    </p>
                  </button>
                ))}

              </div>
            </div>

          ) : (

            <div className="max-w-3xl mx-auto space-y-7">

              {messages.map((msg, index) => (

                <div
                  key={msg.id || index}
                  className={`flex gap-3 ${
                    msg.role === "user"
                      ? "justify-end"
                      : "justify-start"
                  }`}
                >

                  {/* Assistant Icon */}
                  {msg.role === "assistant" && (
                    <div className="w-9 h-9 shrink-0 bg-blue-600 text-white rounded-xl flex items-center justify-center">
                      <Bot size={21} />
                    </div>
                  )}

                  {/* Message */}
                  <div
                    className={`max-w-[85%] rounded-2xl p-4 ${
                      msg.role === "user"
                        ? "bg-blue-600 text-white"
                        : "bg-white border border-slate-200 shadow-sm"
                    }`}
                  >

                    <div className="text-sm leading-7 prose prose-slate max-w-none">
                      <ReactMarkdown remarkPlugins={[remarkGfm]}>
                        {msg.content}
                      </ReactMarkdown>
                    </div>

                    {/* PDF Sources */}
                    {msg.sources?.length > 0 && (
                      <div className="mt-5 border-t pt-3">

                        <p className="text-xs font-bold text-slate-500 mb-2">
                          SOURCES
                        </p>

                        {msg.sources.map((source, i) => (
                          <div
                            key={i}
                            className="flex gap-2 items-center text-xs text-slate-500 mb-2"
                          >
                            <FileText size={15} />

                            <span>
                              {typeof source === "string"
                                ? source
                                : `${source.document || source.filename || "Document"}${
                                    source.page
                                      ? `, Page ${source.page}`
                                      : ""
                                  }`}
                            </span>
                          </div>
                        ))}

                      </div>
                    )}

                  </div>

                  {/* User Icon */}
                  {msg.role === "user" && (
                    <div className="w-9 h-9 shrink-0 bg-slate-200 rounded-xl flex items-center justify-center">
                      <User size={20} />
                    </div>
                  )}

                </div>

              ))}

              {/* Loading Animation */}
              {loading && (
                <div className="flex items-center gap-3 text-blue-600">
                  <LoaderCircle
                    className="animate-spin"
                    size={22}
                  />

                  <span className="text-sm">
                    FinBase AI is thinking...
                  </span>
                </div>
              )}

            </div>
          )}

        </section>

        {/* Message Input */}
        <footer className="bg-white border-t border-slate-200 p-4 md:px-10 md:py-6">

          <div className="max-w-3xl mx-auto">

            <form
              onSubmit={(e) => {
                e.preventDefault();
                sendMessage();
              }}
              className="flex items-center gap-3 border border-slate-300 rounded-2xl p-2 shadow-sm focus-within:border-blue-500"
            >

              <input
                value={question}
                onChange={(e) => setQuestion(e.target.value)}
                placeholder="Ask anything about banking..."
                className="flex-1 outline-none px-3 py-3 text-sm min-w-0"
                disabled={loading || historyLoading}
              />

              <button
                type="submit"
                disabled={loading || historyLoading || !question.trim()}
                className="bg-blue-600 text-white p-3 rounded-xl hover:bg-blue-700 disabled:opacity-40"
              >
                <Send size={19} />
              </button>

            </form>

            <p className="text-center text-xs text-slate-400 mt-3">
              FinBase AI can make mistakes. Verify important banking information.
            </p>

          </div>
        </footer>

      </main>
    </div>
  );
}

export default App;
