import { NgModule } from '@angular/core';
import { BrowserModule } from '@angular/platform-browser';
import { BrowserAnimationsModule } from '@angular/platform-browser/animations'; // Important for Material

import { AppRoutingModule } from './app-routing.module';
import { AppComponent } from './app.component';
import { CoreModule } from './core/core.module';
import { SharedModule } from './shared/shared.module';
import { HomeComponent } from './home/home.component';
import { ProfileComponent } from './user/profile/profile.component';
import { ItineraryModule } from './itinerary/itinerary.module';
import { HelpCenterComponent } from './pages/help-center/help-center.component';
import { ContactComponent } from './pages/contact/contact.component';
import { TermsComponent } from './pages/terms/terms.component';
import { PrivacyPolicyComponent } from './pages/privacy-policy/privacy-policy.component';
import { TermsAndConditionsComponent } from './pages/terms-and-conditions/terms-and-conditions.component';

import { HttpClientModule, HttpClient, HTTP_INTERCEPTORS } from '@angular/common/http';
import { TranslateModule, TranslateLoader, MissingTranslationHandler, MissingTranslationHandlerParams } from '@ngx-translate/core';
import { Observable } from 'rxjs';

// Custom Loader to bypass version compatibility issues and browser caching
export class CustomTranslateLoader implements TranslateLoader {
    constructor(private http: HttpClient) {}
    getTranslation(lang: string): Observable<any> {
        console.log(`[I18N] Loading translations for: ${lang}`);
        // Append a timestamp to completely bust browser cache
        const url = `./assets/i18n/${lang}.json?v=${new Date().getTime()}`;
        return this.http.get(url);
    }
}

export function HttpLoaderFactory(http: HttpClient) {
    return new CustomTranslateLoader(http);
}

export class CustomMissingTranslationHandler implements MissingTranslationHandler {
    handle(params: MissingTranslationHandlerParams) {
        console.warn(`[I18N Warning] Missing translation for key: ${params.key}`);
        const parts = params.key.split('.');
        const lastPart = parts[parts.length - 1];
        if (lastPart) {
            return lastPart.charAt(0).toUpperCase() + lastPart.slice(1).toLowerCase().replace(/_/g, ' ');
        }
        return params.key;
    }
}

import { provideCharts, withDefaultRegisterables } from 'ng2-charts';

@NgModule({
    declarations: [
        AppComponent,
        HomeComponent,
        ProfileComponent,
        HelpCenterComponent,
        ContactComponent,
        TermsComponent,
        PrivacyPolicyComponent,
        TermsAndConditionsComponent
    ],
    imports: [
        BrowserModule,
        AppRoutingModule,
        BrowserAnimationsModule,
        CoreModule,
        HttpClientModule,
        TranslateModule.forRoot({
            defaultLanguage: 'en',
            loader: {
                provide: TranslateLoader,
                useFactory: HttpLoaderFactory,
                deps: [HttpClient]
            },
            missingTranslationHandler: {
                provide: MissingTranslationHandler,
                useClass: CustomMissingTranslationHandler
            },
            useDefaultLang: true
        }),
        SharedModule,
        ItineraryModule
    ],
    providers: [
        provideCharts(withDefaultRegisterables())
    ],
    bootstrap: [AppComponent]
})
export class AppModule { }
