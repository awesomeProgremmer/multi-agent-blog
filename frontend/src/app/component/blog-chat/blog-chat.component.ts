import { Component } from '@angular/core';
import { BlogService } from '../../services/blog.service';
import { concatMap, delay, delayWhen, from, of } from 'rxjs';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { AgentMeta, Message } from '../../model';

@Component({
  selector: 'app-blog-chat',
  standalone: true,
  imports: [CommonModule,FormsModule],
  templateUrl: './blog-chat.component.html',
  styleUrl: './blog-chat.component.scss'
})
export class BlogChatComponent {

  topic = '';
  loading = false;
  messages: Message[] = [];
  finalBlog = '';
  showBlog = false;
  activeAgent = '';


  agents: AgentMeta[] = [
    { id: 'researcher', label: 'Researcher', icon: '🔍', color: '#1D9E75' },
    { id: 'writer',     label: 'Writer',     icon: '✍️',  color: '#7F77DD' },
    { id: 'editor',     label: 'Editor',     icon: '📝', color: '#378ADD' },
    { id: 'verifier',   label: 'Verifier',   icon: '✅', color: '#EF9F27' },
    { id: 'publisher',  label: 'Publisher',  icon: '🚀', color: '#D85A30' },
  ];

  constructor(private blogservice:BlogService){

  }


  getAgent(id:String): AgentMeta {
   return this.agents.find( a => a.id === id) || this.agents[0];
  }


  generate(){
    const topic = this.topic.trim();

    if(!topic || this.loading)
       return ;

    this.loading = true;
    this.topic = '';
    this.finalBlog='';
    this.showBlog = false;
    this.messages.push( {role:'user', text:topic});

    this.blogservice.generateBlog('topic').subscribe({
      next: (result) => {
        from(result.agents).pipe(

          concatMap( ag => of(ag).pipe(delay(800)))
        ).subscribe({
            next: (ag:any ) =>{
              this.activeAgent = ag.agent;
              this.messages.push({ role: 'agent', agent: ag.agent, text: ag.output });
            },
            complete:   () =>{
              this.activeAgent ='';
             if(result.final_blog){
              this.finalBlog =  result.final_blog;  
               this.messages.push({
              role: 'system',
              text: '✅ Blog generation complete! Click View Blog to read the final post.'
            });

             }
             this.loading = false;
            } 
        });
      },
      error: () => {
      this.messages.push({ role: 'system', text: '⚠️ Something went wrong. Try again.' });
      this.activeAgent = '';
      this.loading = false;
    }
    });


  }

}
