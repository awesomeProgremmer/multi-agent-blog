import { Component } from '@angular/core';
import { BlogChatComponent } from "./component/blog-chat/blog-chat.component";

@Component({
  selector: 'app-root',
  imports: [BlogChatComponent],
  templateUrl: './app.component.html',
  styleUrl: './app.component.scss'
})
export class AppComponent {
  title = 'fronend';
}
