# Roadmap: Home AI Agent (智能居家 AI 助手)

## Overview

This roadmap transforms the Home AI Agent from concept to reality through 6 phases, delivering incremental value at each stage. Starting with a robust foundation on Raspberry Pi, progressing through core voice capabilities, memory personalization, web intelligence, IoT integration, and finally visual perception. Each phase builds upon previous work and enables natural progression from simple to complex capabilities. The journey prioritizes offline-first voice interaction and long-term memory as core differentiators, with all other features designed as modular extensions.

## Phases

**Phase Numbering:**
- Integer phases (1, 2, 3): Planned milestone work
- Decimal phases (2.1, 2.2): Urgent insertions (marked with INSERTED)

Decimal phases appear between their surrounding integers in numeric order.

- [ ] **Phase 1: Foundation & Infrastructure** - Core hardware setup, framework architecture, and persistent storage
- [ ] **Phase 2: Voice Conversation System** - Offline wake word, speech recognition, TTS, and natural dialogue
- [ ] **Phase 3: Long-Term Memory & Personalization** - Persistent preferences, custom persona, and context retention
- [ ] **Phase 4: Web Retrieval & Intelligence** - RAG system, tool calling, and web-based information gathering
- [ ] **Phase 5: IoT Hub & Device Control** - Device discovery, voice control, automation scenes, and monitoring
- [ ] **Phase 6: Visual Recognition** - Security camera monitoring, anomaly detection, and event triggering

## Phase Details

### Phase 1: Foundation & Infrastructure
**Goal**: Raspberry Pi configured as reliable 24/7 home hub with modular framework and persistent storage
**Depends on**: Nothing (first phase)
**Requirements**: INFRA-01, INFRA-02, INFRA-03, INFRA-04
**Success Criteria** (what must be TRUE):
  1. Raspberry Pi boots automatically and restarts on failure (no manual intervention required)
  2. Developer can SSH into Pi remotely from development machine
  3. Core framework is running with modular architecture supporting hot-pluggable components
  4. Local database is operational and accessible for storing system state
  5. Basic logging shows system health and error tracking in real-time
**Plans**: TBD

Plans:
- [x] 01-01: Hardware setup and OS configuration
- [x] 01-02: Framework architecture and module system
- [x] 01-03: Database and persistent storage implementation
- [x] 01-04: Logging and monitoring system setup

---

### Phase 2: Voice Conversation System
**Goal**: User can interact with assistant via natural voice commands without requiring internet connection
**Depends on**: Phase 1 (Foundation & Infrastructure)
**Requirements**: VOICE-01, VOICE-02, VOICE-03, VOICE-04, VOICE-05, VOICE-06
**Success Criteria** (what must be TRUE):
  1. User can wake assistant with offline wake word detection and receive acknowledgment
  2. User can speak commands and receive accurate transcription (>85% for common phrases)
  3. Assistant responds with natural-sounding offline TTS voice synthesis
  4. User can engage in multi-turn conversation with context maintained within session
  5. Assistant emotionally adapts responses to conversational tone (casual, formal, concerned)
  6. User receives clarification prompts when speech recognition fails or is ambiguous
**Plans**: TBD

Plans:
- [ ] 02-01: Wake word detection implementation
- [ ] 02-02: Local speech recognition setup
- [ ] 02-03: Offline TTS synthesis configuration
- [ ] 02-04: Conversation engine with context tracking
- [ ] 02-05: Error handling and clarification dialogs

---

### Phase 3: Long-Term Memory & Personalization
**Goal**: Assistant remembers user information across sessions and can adapt to user preferences
**Depends on**: Phase 2 (Voice Conversation System)
**Requirements**: MEM-01, MEM-02, MEM-03, MEM-04, MEM-05
**Success Criteria** (what must be TRUE):
  1. Assistant recalls user preferences from previous sessions without manual re-entry
  2. User can configure AI persona settings (name, personality, speaking style) via voice or config file
  3. Assistant references past conversations and preferences in current dialogue naturally
  4. User can query saved preferences: "What do you know about me?" and receive accurate summary
  5. Assistant retrieves relevant memories based on context (recent events prioritized over historical)
**Plans**: TBD

Plans:
- [ ] 03-01: Persistent storage integration for memory
- [ ] 03-02: Persona configuration system
- [ ] 03-03: Memory retrieval and context ranking
- [ ] 03-04: Preference management interface

---

### Phase 4: Web Retrieval & Intelligence
**Goal**: Assistant can search web, gather information, and synthesize responses from multiple sources
**Depends on**: Phase 2 (Voice Conversation System), Phase 3 (Memory for context enhancement)
**Requirements**: WEB-01, WEB-02, WEB-03, WEB-04, WEB-05, WEB-06
**Success Criteria** (what must be TRUE):
  1. User can request web search via voice: "Search for latest Python tutorials" and receive results
  2. Assistant summarizes web search results into concise spoken response (not raw text)
  3. User can query news headlines: "What's happening today?" and hear relevant news summary
  4. RAG system retrieves relevant context from knowledge base to enhance query responses
  5. Tool calling mechanism enables assistant to chain multiple information sources (search + database + API)
  6. Assistant attributes information sources: "According to [source]..." in spoken responses
**Plans**: TBD

Plans:
- [ ] 04-01: Web search API integration
- [ ] 04-02: RAG system implementation
- [ ] 04-03: Tool calling framework
- [ ] 04-04: News and information summarization

---

### Phase 5: IoT Hub & Device Control
**Goal**: User can control smart home devices through natural voice commands and monitor device status
**Depends on**: Phase 1 (Foundation & Infrastructure), Phase 2 (Voice Conversation System)
**Requirements**: IOT-01, IOT-02, IOT-03, IOT-04, IOT-05, IOT-06
**Success Criteria** (what must be TRUE):
  1. User can control devices with natural voice: "Turn on living room lights" and see immediate action
  2. System automatically discovers new devices across protocols (MQTT, HomeKit, Mi Home, Zigbee)
  3. User can query device status: "Is the bedroom light on?" and receive accurate state
  4. Automation scenes trigger multiple devices: "Set movie mode" dims lights, closes curtains, turns on TV
  5. User can review device history: "When was the front door last opened?" with timestamped log
  6. Assistant notifies user of device failures: "Living room light not responding, check connection"
**Plans**: TBD

Plans:
- [ ] 05-01: Protocol abstraction layer (MQTT, HomeKit, Mi Home, Zigbee)
- [ ] 05-02: Device discovery and pairing system
- [ ] 05-03: Voice command parser for device control
- [ ] 05-04: Automation scene engine
- [ ] 05-05: Device state monitoring and logging

---

### Phase 6: Visual Recognition
**Goal**: System monitors security cameras and alerts user to presence/absence anomalies
**Depends on**: Phase 1 (Foundation & Infrastructure), Phase 2 (Voice Conversation System)
**Requirements**: VIS-01, VIS-02, VIS-03, VIS-04, VIS-05
**Success Criteria** (what must be TRUE):
  1. Security camera feed is continuously monitored for presence/absence changes
  2. Anomalous presence detected and logged with timestamp and captured image
  3. User receives specific voice notification: "Motion detected in living room at 3PM"
  4. Event images are stored locally and accessible via web dashboard for review
  5. User can query security history: "Show me security events from today"
**Plans**: TBD

Plans:
- [ ] 06-01: Camera feed integration
- [ ] 06-02: Presence/absence detection model
- [ ] 06-03: Event trigger and notification system
- [ ] 06-04: Security event logging and history

---

## Dependency Analysis

### Sequential Dependencies

**Phase 1 → Phase 2, Phase 5, Phase 6**
- Foundation provides the hardware, framework, and database that all other phases rely on
- Voice, IoT, and Vision all need the infrastructure; Voice, IoT, and Vision can work independently after Phase 1 is complete

**Phase 2 → Phase 3, Phase 4 (Memory can be developed independently after Voice is complete)**
- Voice provides the conversational interface that Memory and Web Retrieval need
- Memory enhances context for Web Retrieval, making responses more relevant

**Phase 1 → Phase 5 (parallel with Voice)**
- IoT only needs foundation; could be developed in parallel with Phase 2 if resources allow

**Phase 1 → Phase 6 (parallel with Voice)**
- Vision only needs foundation; could be developed in parallel with Phase 2 if resources allow

### Parallel Development Opportunities

Phases 2, 5, and 6 all depend only on Phase 1, allowing for:
- **Option A**: Sequential development (recommended for single developer)
  - Phase 1 → Phase 2 → Phase 3 → Phase 4 → Phase 5 → Phase 6
  
- **Option B**: Parallel modules (if developer has time to work on multiple tracks)
  - After Phase 1:
    - Track 1: Phase 2 → Phase 3 → Phase 4
    - Track 2: Phase 5 (IoT)
    - Track 3: Phase 6 (Vision)
  - Merge tracks at integration

**Recommendation**: Follow sequential development for manageable learning curve and focused progress.

### Integration Points

- **Phase 3** integrates with Phase 2 to provide context-enhanced conversations
- **Phase 4** uses memory (Phase 3) to personalize web retrieval results
- **Phase 5** and **Phase 6** use voice interface (Phase 2) for user interaction

---

## Risk Mitigation Strategies

### Technical Risks

| Risk | Impact | Mitigation |
|------|--------|------------|
| **Speech recognition accuracy < 85%** | Poor user experience, frustration | Test multiple offline STT models (Vosk, Whisper.cpp, Coqui); allow fallback to cloud STT for critical commands; tune sensitivity parameters |
| **Wake word false positives** | Unwanted activations, battery drain if applicable | Test multiple wake word engines (Porcupine, Snowboy alternatives); tune sensitivity threshold; implement cooldown periods between triggers |
| **Cloud LLM API failures during network interruption** | No AI responses during connectivity issues | Implement graceful degradation with cached responses; queue non-critical queries for retry; implement local fallback for critical commands |
| **IoT protocol incompatibility** | Unable to control devices | Start with single protocol (MQTT as simplest); implement protocol-specific adapters; document supported device models; test with real hardware early |
| **Raspberry Pi resource constraints** | Slow response, crashes during peak load | Profile memory and CPU usage; offload compute-intensive tasks to laptop; implement request queuing; optimize model sizes |
| **Vision model latency** | Delayed security alerts, missed events | Use lightweight models (MobileNet, EfficientNet); implement frame skipping; process on laptop for heavy tasks; test with multiple cameras early |

### Project Risks

| Risk | Impact | Mitigation |
|------|--------|------------|
| **Developer skill gaps in Python/IoT** | Slow progress, poor code quality | Start with well-documented libraries; use GPT assistance for coding; write comprehensive tests early; code review via GPT/stackoverflow |
| **Hardware compatibility issues** | Unable to integrate devices | Research device compatibility upfront; start with common devices (Philips Hue, Tasmota); document tested hardware; join community forums |
| **Scope creep** | Incomplete core features, extended timeline | Strictly follow phased approach; defer v2 features; revisit ROADMAP after each phase; track time spent per feature |
| **Data privacy concerns** | Hesitation to use cloud services | Implement local-first architecture; encrypt cloud API calls; document data flow; provide configuration for cloud vs. local processing |

### Testing Strategy

| Testing Type | Coverage | Tools |
|--------------|----------|-------|
| **Unit tests** | Each module, function, and API endpoint | pytest, unittest |
| **Integration tests** | Module interactions (voice → database, IoT → voice) | pytest fixtures, mock hardware |
| **End-to-end tests** | User journeys (voice command → device action → confirmation) | pytest with hardware simulation |
| **Performance tests** | Response latency, memory usage, CPU load | memory_profiler, cProfile |
| **Manual tests** | Voice recognition accuracy, wake word reliability | Real-world usage logging |

**Testing Requirements**:
- Each phase requires comprehensive unit tests before proceeding
- Integration tests for module interactions
- Manual testingfor voice and IoT interactions with real hardware
- Performance benchmarking for Raspberry Pi resource constraints

---

## Technology Stack Recommendations

### Core Infrastructure (Phase 1)

| Component | Library/Tool | Rationale | Alternatives |
|-----------|-------------|-----------|--------------|
| **OS** | Raspberry Pi OS Lite (64-bit) | Official, optimized for Pi, minimal overhead | Ubuntu Server, DietPi |
| **Framework** | Python with modular plugin architecture | Flexibility, easy system; supports hot-pluggable modules | Microservices (overkill for single user) |
| **Database** | SQLite (via SQLAlchemy ORM) | Local, no setup, sufficient for single-user data | PostgreSQL (if needed later) |
| **Logging** | Python logging + Prometheus metrics | Standard library + production-ready metrics | ELK stack (overkill for personal use) |
| **Process Manager** | systemd + supervisord | Auto-restart, dependency management | Docker (add complexity) |

### Voice System (Phase 2)

| Component | Library/Tool | Rationale | Alternatives |
|-----------|-------------|-----------|--------------|
| **Wake Word** | Porcupine (Picovoice) | Accurate, customizable wake words, offline | Snowboy (deprecated), Vosk (lower accuracy) |
| **Speech-to-Text** | Whisper.cpp or Vosk | Offline, good accuracy, low resource | Google Cloud STT (requires internet), Coqui STT |
| **Text-to-Speech** | Piper TTS or Coqui TTS | Natural voice, offline, low latency | Festival, espeak (robotic voice) |
| **Conversation Engine** | LangChain + custom prompt templates | State management, tool calling, LLM abstraction | Direct API calls (less structured) |
| **LLM API** | OpenAI API or Claude API or DeepSeek API | State-of-the-art performance, tool calling support | Local LLM (LLaMA, Mistral) - requires more compute |

### Memory & Personalization (Phase 3)

| Component | Library/Tool | Rationale | Alternatives |
|-----------|-------------|-----------|--------------|
| **Data Storage** | SQLite + SQLAlchemy ORM | Structured storage with ORM abstraction | File-based JSON (less query flexibility) |
| **Memory Retrieval** | Custom ranking algorithm + embeddings | Context-aware retrieval, semantic search | Keyword matching (less intelligent) |
| **Persona Config** | YAML/JSON configuration files | Human-readable, easy editing | Database config (over-engineering) |

### Web Retrieval (Phase 4)

| Component | Library/Tool | Rationale | Alternatives |
|-----------|-------------|-----------|--------------|
| **RAG System** | LangChain + ChromaDB/FAISS | Vector store for semantic search, easy integration | Custom vector store (more work) |
| **Web Search** | SerpAPI or DuckDuckGo API | Structured search results, privacy-respecting (DDG) | Google Custom Search (rate limits, cost) |
| **Tool Calling** | LangChain Tool framework | Structured tool abstraction, error handling | Custom framing (more boilerplate) |
| **News API** | NewsAPI or RSS feeds | Aggregated news sources | Web scraping (fragile, maintenance) |

### IoT Hub (Phase 5)

| Component | Library/Tool | Rationale | Alternatives |
|-----------|-------------|-----------|--------------|
| **MQTT** | paho-mqtt + Mosquitto broker | Standard protocol, wide device support | Custom TCP (reinventing wheel) |
| **HomeKit** | HAP-python | Apple HomeKit integration | Home Assistant (full system, heavy) |
| **Mi Home (米家)** | python-miio or miio library | Xiaomi ecosystem support | Official Mi Home app (no programmatic control) |
| **Zigbee** | zigpy + zigbee-herdsman | Python nativeZigbee stack | Zigbee2MQTT (separate service) |
| **Automation Engine** | Custom rules engine | Tailored to project needs | Node-RED (separate service, complexity) |

### Visual Recognition (Phase 6)

| Component | Library/Tool | Rationale | Alternatives |
|-----------|-------------|-----------|--------------|
| **Camera Integration** | OpenCV + PiCamera | Standard computer vision library, Pi support | ffmpeg (lower-level, harder integration) |
| **Object Detection** | MobileNet SSD or EfficientDet-Lite | Lightweight models for Pi, real-time performance | YOLO (heavier, may need laptop offload) |
| **Event Trigger** | Custom event system with Redis/message queue | Decouple detection from action, reliability | Direct function calls (less flexible) |
| **Storage** | Local filesystem + SQLite metadata | Simple, no external services | Cloud storage (privacy concerns) |

---

## Directory Structure Proposal

```
home-ai-agent/
├── .planning/                  # Project planning documents
│   ├── PROJECT.md              # Project context and decisions
│   ├── REQUIREMENTS.md         # Structured requirements
│   ├── ROADMAP.md              # Phased roadmap
│   ├── STATE.md                # Current project state
│   └── config.json              # Project configuration
│
├── src/                        # Source code
│   ├── core/                   # Phase 1: Core framework
│   │   ├── __init__.py
│   │   ├── config.py           # Configuration management
│   │   ├── module_loader.py   # Hot-pluggable module system
│   │   ├── database.py        # Database connection and ORM models
│   │   └── logging_system.py  # Logging and metrics
│   │
│   ├── voice/                  # Phase 2: Voice conversation
│   │   ├── __init__.py
│   │   ├── wake_word.py        # Offline wake word detection
│   │   ├── stt.py              # Speech-to-text
│   │   ├── tts.py              # Text-to-speech
│   │   ├── conversation.py    # Conversation engine
│   │   └── llm_client.py      # LLM API client
│   │
│   ├── memory/                 # Phase 3: Long-term memory
│   │   ├── __init__.py
│   │   ├── storage.py          # Persistent storage
│   │   ├── retrieval.py        # Context-aware retrieval
│   │   ├── persona.py          # Persona configuration
│   │   └── preferences.py      # Preference management
│   │
│   ├── web_retrieval/          # Phase 4: Web intelligence
│   │   ├── __init__.py
│   │   ├── search.py           # Web search API
│   │   ├── rag.py              # RAG system
│   │   ├── tools.py            # Tool calling framework
│   │   └── news.py             # News aggregator
│   │
│   ├── iot/                    # Phase 5: IoT hub
│   │   ├── __init__.py
│   │   ├── protocols/           # Protocol adapters
│   │   │   ├── mqtt_adapter.py
│   │   │   ├── homekit_adapter.py
│   │   │   ├── mihom_adapter.py
│   │   │   └── zigbee_adapter.py
│   │   ├── discovery.py         # Device discovery
│   │   ├── control.py          # Device control
│   │   ├── scenes.py           # Automation scenes
│   │   └── monitoring.py      # Device state monitoring
│   │
│   ├── vision/                 # Phase 6: Visual recognition
│   │   ├── __init__.py
│   │   ├── camera.py            # Camera feed integration
│   │   ├── detection.py        # Presence/absence detection
│   │   ├── events.py           # Event trigger system
│   │   └── security_log.py     # Security event logging
│   │
│   └── utils/                  # Shared utilities
│       ├── __init__.py
│       ├── audio.py            # Audio processing helpers
│       ├── network.py          # Network utilities
│       └── hardware.py         # Hardware abstraction
│
├── tests/                      # All tests
│   ├── unit/                   # Unit tests (one per module)
│   │   ├── test_core/
│   │   ├── test_voice/
│   │   ├── test_memory/
│   │   ├── test_web_retrieval/
│   │   ├── test_iot/
│   │   └── test_vision/
│   ├── integration/            # Integration tests
│   │   ├── test_voice_memory_integration.py
│   │   ├── test_iot_voice_integration.py
│   │   └── test_vision_voice_integration.py
│   └── e2e/                    # End-to-end tests
│       ├── test_voice_command_flow.py
│       └── test_iot_control_flow.py
│
├── config/                     # Configuration files
│   ├── default_config.yaml     # Default settings
│   ├── persona_config.yaml     # AI persona configuration
│   ├── iot_config.yaml         # IoT device mappings
│   └── vision_config.yaml      # Vision model settings
│
├── data/                       # Persistent data storage
│   ├── database.db             # SQLite database
│   ├── memory/                 # Memory storage
│   │   ├── preferences.json
│   │   └── conversation_history.db
│   └── security/               # Security event storage
│       └── events/
│
├── logs/                       # Application logs
│   ├── app.log                 # Main application log
│   ├── errors.log              # Error log
│   └── metrics/                # Prometheus metrics
│
├── models/                     # ML models (downloaded)
│   ├── wake_word/              # Wake word models
│   ├── stt/                    # Speech-to-text models
│   ├── tts/                    # Text-to-speech models
│   └── vision/                 # Vision models
│
├── scripts/                    # Utility scripts
│   ├── setup_pi.sh             # Raspberry Pi setup
│   ├── install_dependencies.sh # Dependency installation
│   └── run_tests.sh            # Test runner
│
├── docs/                       # Documentation
│   ├── setup_guide.md          # Hardware setup
│   ├── configuration.md        # Configuration guide
│   ├── api_reference.md        # Module API docs
│   └── troubleshooting.md      # Common issues
│
├── requirements.txt            # Python dependencies
├── setup.py                    # Package setup
├── README.md                   # Project overview
└── LICENSE                     # License file
```

---

## Progress

**Execution Order:**
Phases execute in numeric order: 1 → 2 → 3 → 4 → 5 → 6

| Phase | Plans Complete | Status | Completed |
|-------|----------------|--------|-----------|
| 1. Foundation & Infrastructure | 4/4 | Complete   | 2026-04-01 |
| 2. Voice Conversation System | 0/5 | Not started | - |
| 3. Long-Term Memory & Personalization | 0/4 | Not started | - |
| 4. Web Retrieval & Intelligence | 0/4 | Not started | - |
| 5. IoT Hub & Device Control | 0/5 | Not started | - |
| 6. Visual Recognition | 0/4 | Not started | - |

---
*Roadmap created: 2026-04-01*
*Last updated: 2026-04-01 after plan 01-04 complete*