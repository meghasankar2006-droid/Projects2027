import re

with open('frontend/src/App.tsx', 'r', encoding='utf-8') as f:
    content = f.read()

# Replacements list
replacements = {
    "🎉": "Success: ",
    "❌": "Error: ",
    "✅": "Success: ",
    "📍": '<MapPin className="h-3.5 w-3.5 mr-1 inline text-slate-400" />',
    "📄": '<FileText className="h-4 w-4 mr-1 text-indigo-500 inline" />',
    "🚀": '<Sparkles className="h-4 w-4 mr-1 inline" />',
    "⚡": '<Sparkles className="h-4 w-4 mr-1 inline" />',
    "💼": '<Briefcase className="h-4 w-4 mr-1 inline" />',
    "🎤": '<Users className="h-4 w-4 mr-1 inline" />',
    "✉": '<Mail className="h-4 w-4 mr-1 inline" />',
    "➕": '<Plus className="h-4 w-4 mr-1 inline" />',
    "🔍": '<Search className="h-4 w-4 mr-1 inline" />',
    "🎯": '<Award className="h-4 w-4 mr-1 inline" />',
    "🧬": '<Users className="h-4 w-4 mr-1 inline" />',
    "⭐": '<Star className="h-4 w-4 mr-1 inline" />',
    "🏢": '<Globe className="h-4 w-4 mr-1 inline" />',
    "✉️": '<Mail className="h-4 w-4 mr-1 inline" />',
    "👥": '<Users className="h-4 w-4 mr-1 inline" />',
    "🎓": '<BookOpen className="h-4 w-4 mr-1 inline" />',
    "✨": '<Sparkles className="h-4 w-4 mr-1 inline" />',
    "🔄": '<RefreshCw className="h-4 w-4 mr-1 inline" />',
    "📅": '<Calendar className="h-4 w-4 mr-1 inline" />',
    "📊": '<TrendingUp className="h-4 w-4 mr-1 inline" />',
    "📋": '<ClipboardList className="h-4 w-4 mr-1 inline" />',
    "🗂": '<ClipboardList className="h-4 w-4 mr-1 inline" />',
    "⚔": '<Shield className="h-4 w-4 mr-1 inline" />',
    "⚠️": '<AlertCircle className="h-4 w-4 mr-1 inline text-rose-500" />',
    "📞": '<Phone className="h-4 w-4 mr-1 inline" />',
    "💾": '<Settings className="h-4 w-4 mr-1 inline" />',
    "👤": '<Users className="h-4 w-4 mr-1 inline" />',
    "📎": '<ClipboardList className="h-4 w-4 mr-1 inline" />',
    "📁": '<Folder className="h-3.5 w-3.5 mr-1 inline" />',
    "✕": '✕',
    "✓": '✓',
    "✔️": '<Check className="h-4 w-4 mr-1 inline" />',
    "🔗": '<Globe className="h-4 w-4 mr-1 inline" />',
    "📧": '<Mail className="h-4 w-4 mr-1 inline" />',
    "📥": '<Plus className="h-4 w-4 mr-1 inline" />',
    "\ufe0f": "",
}

for emoji, replacement in replacements.items():
    content = content.replace(emoji, replacement)

# Write back
with open('frontend/src/App.tsx', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done! Emoji replacement complete.")
