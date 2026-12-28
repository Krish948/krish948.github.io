(function(root,factory){const api=factory();if(typeof module==="object"&&module.exports)module.exports=api;else root.PortfolioLogic=api;})(typeof window!=="undefined"?window:this,function(){
"use strict";
const norm=s=>String(s||'').toLowerCase().normalize('NFKD').replace(/[^a-z0-9\s]/g,' ').replace(/\s+/g,' ').trim();
function answer(data,question){const q=norm(question);if(!q)return 'Ask a question about Krish’s portfolio.';for(const p of data.projects){if(q.includes(norm(p.name))||q.includes(p.id.replaceAll('-',' '))){return p.name+' — '+p.summary+'\nScope: '+p.features.slice(0,3).join('; ')+'.\nTechnologies: '+p.stack.join(', ')+'.\n'+p.evidence}}
    if(/\b(hackathon|hackathons|awards|award|winner|win|won|rank|jarvis|design hackathon|achievement|achievements|podium)\b/.test(q))return 'Krish has two hackathon podium finishes: '+data.awards.join('; ')+'. He was also invited as a Student Mentor & Evaluator at PitchVerse in October 2026.';
    if(/\b(certification|certifications|certificate|certificates|oracle|intel|arcade)\b/.test(q))return 'Professional learning: '+data.certifications.join('; ')+'. Certificate verification links have not been supplied.';
    if(/\b(education|college|degree|cgpa|grade|graduation|year|student|academic)\b/.test(q))return data.education;
    if(/\b(intern|internship|internships|experience|work experience|persevex|mentor|mentorship)\b/.test(q))return data.experience.map(x=>x[1]+' — '+x[2]+' ('+x[0]+'). '+x[3]).join('\n\n');
    if(/\b(leadership|leader|club|csi|swdc|admin head|ecell|responsibility)\b/.test(q))return data.leadership.map(x=>x[1]+' — '+x[2]+' ('+x[0]+')').join('\n');
    if(/\b(skills|skill|languages|language|technology|technologies|tech stack|stack|framework|frameworks|python|react|typescript|javascript|node|supabase|database|automation)\b/.test(q))return data.skills.map(x=>x[0]+': '+x[1].join(', ')).join('\n');
    if(/\b(project|projects|portfolio|github|demo|source|case study|case studies)\b/.test(q))return 'Featured projects: '+data.projects.slice(0,3).map(p=>p.name+' — '+p.summary).join('\n')+'\nExplore all case studies in the Projects section. GitHub: '+data.github;
    if(/\b(contact|email|mail|linkedin|hire|reach|connect|collaborate|available|availability)\b/.test(q))return 'Email: '+data.email+'\nLinkedIn: '+data.linkedin+'\nGitHub: '+data.github+'\nYou can contact Krish directly about opportunities. Availability has not been confirmed.';
    if(/\b(resume|cv|recruiter)\b/.test(q))return 'The latest uploaded PDF is available via the Résumé download and Recruiter View. Portfolio: '+data.base;
    if(/\b(who|about|krish|location|mumbai|introduce|summary|name)\b/.test(q))return 'Krish Gupta is a third-year Computer Engineering undergraduate in Mumbai, India. He builds software projects involving full-stack development, AI and automation, and participates in student leadership and mentorship.';
    return 'I don’t have verified information about that. Ask about projects, skills, education, achievements, experience, leadership, certifications or contact details.'}
function matchesProject(category, text, selected, query){const tokens=norm(query).split(' ').filter(Boolean);return (selected==='All'||category===selected)&&tokens.every(t=>norm(text).includes(t))}
function matchingCommands(commands,value){const tokens=norm(value).split(' ').filter(Boolean);return commands.filter(c=>tokens.every(t=>norm(c.label+' '+c.type).includes(t)))}
return {norm,answer,matchesProject,matchingCommands};
});
