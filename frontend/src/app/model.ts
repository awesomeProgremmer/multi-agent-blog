export interface Message {
  role: 'user' | 'agent' | 'system';
  agent?: string;
  text: string;
}

export interface AgentMeta {
  id: string;
  label: string;
  icon: string;
  color: string;
}