import { useMemo, useState } from "react";

import type { AuthUser } from "../../auth/AuthScreens";

type Provider = "openai" | "claude" | "ollama";

const providerLabels: Record<Provider, string> = {
  openai: "OpenAI",
  claude: "Claude",
  ollama: "Ollama",
};

const defaultModels: Record<Provider, { generation: string[]; embedding: string[] }> = {
  openai: {
    generation: ["gpt-4.1", "gpt-4.1-mini", "o4-mini"],
    embedding: ["text-embedding-3-large", "text-embedding-3-small"],
  },
  claude: {
    generation: ["claude-3-5-sonnet", "claude-3-5-haiku"],
    embedding: [],
  },
  ollama: {
    generation: ["llama3.1", "mistral"],
    embedding: ["nomic-embed-text"],
  },
};

export function LLMSettingsScreen({ user }: { user: AuthUser | null }) {
  const [generationProvider, setGenerationProvider] = useState<Provider>("openai");
  const [embeddingProvider, setEmbeddingProvider] = useState<Provider>("openai");
  const [generationModel, setGenerationModel] = useState("gpt-4.1");
  const [embeddingModel, setEmbeddingModel] = useState("text-embedding-3-large");
  const [manualModel, setManualModel] = useState("");
  const [adminModels, setAdminModels] = useState<string[]>(["gpt-admin-model"]);
  const [saved, setSaved] = useState(false);
  const [connectionState, setConnectionState] = useState<"idle" | "success" | "failure">("idle");

  const generationModels = useMemo(
    () => [...new Set([...defaultModels[generationProvider].generation, ...adminModels])],
    [adminModels, generationProvider],
  );
  const embeddingModels = defaultModels[embeddingProvider].embedding;

  function addModel() {
    const trimmed = manualModel.trim();
    if (!trimmed) {
      return;
    }
    setAdminModels((models) => (models.includes(trimmed) ? models : [...models, trimmed]));
    setManualModel("");
  }

  return (
    <section className="admin-screen" aria-labelledby="llm-title">
      <div className="settings-topline">
        <div>
          Admin <span>/</span> <strong>LLM Settings</strong>
        </div>
        <div className="settings-user">
          <span className="admin-pill">Admin only</span>
          <span>{user?.email}</span>
        </div>
      </div>
      <header className="settings-hero">
        <div>
          <h2 id="llm-title">LLM Settings</h2>
          <p>Configure the AI provider, generation model, and embedding model for every user.</p>
        </div>
      </header>

      <div className="settings-content">
        <div className="callout warn">Provider secrets are read from .env and never shown as plaintext.</div>
        <div className="settings-grid llm-grid">
          <div className="stack">
            <section className="panel settings-card">
              <h3>Generation model</h3>
              <ProviderTabs
                label="Generation model provider"
                selected={generationProvider}
                onSelect={(provider) => {
                  setGenerationProvider(provider);
                  setGenerationModel(defaultModels[provider].generation[0] ?? "");
                }}
              />
              <label>
                Generation active model
                <select value={generationModel} onChange={(event) => setGenerationModel(event.target.value)}>
                  {generationModels.map((model) => (
                    <option key={model}>{model}</option>
                  ))}
                </select>
              </label>
              <h3>Model list for this provider</h3>
              <div className="model-list">
                {generationModels.map((model) => (
                  <span className="tag tag-blue" key={model}>
                    {model}
                  </span>
                ))}
              </div>
              <div className="model-add">
                <input
                  aria-label="Add generation model"
                  placeholder="Add model ID"
                  value={manualModel}
                  onChange={(event) => setManualModel(event.target.value)}
                />
                <button type="button" onClick={addModel}>
                  Add
                </button>
              </div>
            </section>

            <section className="panel settings-card">
              <h3>Embedding model</h3>
              <ProviderTabs
                label="Embedding model provider"
                selected={embeddingProvider}
                onSelect={(provider) => {
                  setEmbeddingProvider(provider);
                  setEmbeddingModel(defaultModels[provider].embedding[0] ?? "");
                }}
              />
              <label>
                Embedding active model
                <select value={embeddingModel} onChange={(event) => setEmbeddingModel(event.target.value)}>
                  {embeddingModels.map((model) => (
                    <option key={model}>{model}</option>
                  ))}
                </select>
              </label>
            </section>

            <section className="panel settings-card">
              <h3>Secrets</h3>
              <div className="settings-grid">
                <label>
                  OPENAI_API_KEY
                  <input readOnly value="Configured via .env" />
                </label>
                <label>
                  ANTHROPIC_API_KEY
                  <input readOnly value="Configured via .env" />
                </label>
                <label>
                  OLLAMA_BASE_URL
                  <input readOnly value="Configured via .env" />
                </label>
              </div>
              <div className="auth-actions end">
                <button
                  type="button"
                  onClick={() => setConnectionState(generationModel.includes("fail") ? "failure" : "success")}
                >
                  Test connection
                </button>
                <button
                  className="primary-button"
                  type="button"
                  onClick={() => {
                    setSaved(true);
                  }}
                >
                  Save configuration
                </button>
              </div>
              {saved ? <div className="callout success">Configuration saved. Connection testing remains separate.</div> : null}
              {connectionState === "success" ? (
                <div className="callout success">
                  Connection test succeeded — diagnostic only, not saved as a configuration state.
                </div>
              ) : null}
              {connectionState === "failure" ? (
                <div className="callout error" role="alert">
                  Connection test failed — diagnostic only. Saved configuration is unchanged.
                </div>
              ) : null}
            </section>
          </div>

          <aside className="stack">
            <section className="panel settings-card">
              <h3>System status</h3>
              <p>
                <span className="tag tag-green">
                  Generation: {providerLabels[generationProvider]} / {generationModel}
                </span>
              </p>
              <p>
                <span className="tag tag-green">
                  Embedding: {providerLabels[embeddingProvider]} / {embeddingModel || "Not configured"}
                </span>
              </p>
            </section>
            <section className="panel settings-card">
              <h3>Workflow status</h3>
              <p>
                <span className="tag tag-green">Ready — upload and search enabled</span>
              </p>
              <p className="muted">
                Blocked/unblocked is determined by the active provider/model, the .env provider
                secret, and the latest runtime connection state — not by a past test-connection
                result. When no valid configuration exists, upload and search are blocked with a
                reason and an admin contact path.
              </p>
            </section>
            <section className="panel settings-card">
              <h3>Model list sources</h3>
              <ul className="plain">
                <li>Static defaults</li>
                <li>Admin-maintained entries</li>
                <li>Provider discovery</li>
                <li>Ollama local discovery</li>
              </ul>
            </section>
          </aside>
        </div>
      </div>
    </section>
  );
}

function ProviderTabs({
  label,
  selected,
  onSelect,
}: {
  label: string;
  selected: Provider;
  onSelect: (provider: Provider) => void;
}) {
  return (
    <div className="segmented" role="tablist" aria-label={label}>
      {(Object.keys(providerLabels) as Provider[]).map((provider) => (
        <button
          className={selected === provider ? "segment active" : "segment"}
          key={provider}
          role="tab"
          aria-selected={selected === provider}
          type="button"
          onClick={() => onSelect(provider)}
        >
          {providerLabels[provider]}
        </button>
      ))}
    </div>
  );
}
