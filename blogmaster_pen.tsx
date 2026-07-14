import React, { useState, useEffect, useRef } from 'react';

export default function BlogMasterPen() {
  const [posts, setPosts] = useState([
    { id: 1, title: '첫 번째 블로그 글', content: '# 안녕하세요!\n여기에 블로그 내용을 작성해보세요.' }
  ]);
  const [activePostId, setActivePostId] = useState(1);
  const [activeTab, setActiveTab] = useState('chat'); // 'chat', 'write', 'preview'
  const [messages, setMessages] = useState([
    { role: 'ai', text: '안녕하세요! 블로그마스터 펜입니다. 어떤 주제로 글을 써볼까요?' }
  ]);
  const [input, setInput] = useState('');

  const activePost = posts.find(p => p.id === activePostId) || posts[0];

  const handleSendMessage = () => {
    if (!input.trim()) return;
    
    const newMessages = [...messages, { role: 'user', text: input }];
    setMessages(newMessages);
    setInput('');

    // AI 응답 시뮬레이션
    setTimeout(() => {
      setMessages(prev => [...prev, { role: 'ai', text: '좋은 아이디어네요! "' + input + '"와 관련하여 글의 구조를 이렇게 잡아보면 어떨까요?' }]);
    }, 1000);
  };

  const updatePostContent = (content) => {
    setPosts(posts.map(p => p.id === activePostId ? { ...p, content } : p));
  };

  return (
    <div className="flex h-screen bg-gray-950 text-gray-100 font-sans">
      {/* 사이드바 */}
      <aside className="w-64 border-r border-gray-800 p-4 flex flex-col">
        <h1 className="text-xl font-bold mb-6 text-indigo-400">BlogMaster Pen</h1>
        <div className="space-y-2">
          {posts.map(post => (
            <button
              key={post.id}
              onClick={() => setActivePostId(post.id)}
              className={`w-full text-left p-3 rounded-lg transition ${activePostId === post.id ? 'bg-indigo-900/50 text-white' : 'hover:bg-gray-800 text-gray-400'}`}
            >
              {post.title}
            </button>
          ))}
        </div>
      </aside>

      {/* 메인 영역 */}
      <main className="flex-1 flex flex-col">
        <header className="border-b border-gray-800 p-4 flex gap-4">
          {['chat', 'write', 'preview'].map(tab => (
            <button
              key={tab}
              onClick={() => setActiveTab(tab)}
              className={`px-4 py-2 rounded-md capitalize ${activeTab === tab ? 'bg-indigo-600 text-white' : 'text-gray-400 hover:text-white'}`}
            >
              {tab === 'chat' ? '대화(AI)' : tab === 'write' ? '편집기' : '미리보기'}
            </button>
          ))}
        </header>

        {}
        <div className="flex-1 overflow-auto p-6">
          {activeTab === 'chat' && (
            <div className="flex flex-col h-full max-w-2xl mx-auto">
              <div className="flex-1 overflow-y-auto space-y-4 mb-4">
                {messages.map((m, i) => (
                  <div key={i} className={`p-4 rounded-xl max-w-[80%] ${m.role === 'user' ? 'bg-indigo-600 ml-auto' : 'bg-gray-800'}`}>
                    {m.text}
                  </div>
                ))}
              </div>
              <div className="flex gap-2">
                <input
                  value={input}
                  onChange={(e) => setInput(e.target.value)}
                  className="flex-1 bg-gray-800 p-3 rounded-lg outline-none"
                  placeholder="AI에게 아이디어를 물어보세요..."
                />
                <button onClick={handleSendMessage} className="bg-indigo-600 px-6 py-2 rounded-lg font-bold">전송</button>
              </div>
            </div>
          )}

          {activeTab === 'write' && (
            <textarea
              className="w-full h-full bg-transparent border-none outline-none resize-none text-lg leading-relaxed"
              value={activePost.content}
              onChange={(e) => updatePostContent(e.target.value)}
            />
          )}

          {activeTab === 'preview' && (
            <div className="max-w-3xl mx-auto prose prose-invert">
              <h2 className="text-3xl font-bold mb-4">{activePost.title}</h2>
              <div className="whitespace-pre-wrap">{activePost.content}</div>
            </div>
          )}
        </div>
      </main>
    </div>
  );
}