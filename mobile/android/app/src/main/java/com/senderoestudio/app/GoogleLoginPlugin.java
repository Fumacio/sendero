package com.senderoestudio.app;

import android.os.CancellationSignal;
import androidx.annotation.NonNull;
import androidx.core.content.ContextCompat;
import androidx.credentials.ClearCredentialStateRequest;
import androidx.credentials.Credential;
import androidx.credentials.CredentialManager;
import androidx.credentials.CredentialManagerCallback;
import androidx.credentials.CustomCredential;
import androidx.credentials.GetCredentialRequest;
import androidx.credentials.GetCredentialResponse;
import androidx.credentials.exceptions.ClearCredentialException;
import androidx.credentials.exceptions.GetCredentialCancellationException;
import androidx.credentials.exceptions.GetCredentialException;
import androidx.credentials.exceptions.NoCredentialException;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.google.android.libraries.identity.googleid.GetSignInWithGoogleOption;
import com.google.android.libraries.identity.googleid.GoogleIdTokenCredential;

/**
 * Entrar con Google en Android, con el Credential Manager del sistema y el botón "Continuar con Google" de la app.
 * signIn({ clientId }) abre la ventana de Google y devuelve { idToken }, que la app manda al servidor para que lo compruebe.
 * clientId es el cliente WEB de Google (el mismo que usa el servidor); Google reconoce esta app por su paquete y la
 * huella de su clave, registrados como cliente de Android en Google Cloud.
 * Errores: "canceled" (la persona cerró la ventana), "none" (no hay cuentas de Google en el teléfono), "error".
 */
@CapacitorPlugin(name = "GoogleLogin")
public class GoogleLoginPlugin extends Plugin {

    @PluginMethod
    public void signIn(PluginCall call) {
        String clientId = call.getString("clientId");
        if (clientId == null || !clientId.endsWith(".apps.googleusercontent.com")) {
            call.reject("Falta el cliente de Google.", "error");
            return;
        }
        GetSignInWithGoogleOption option = new GetSignInWithGoogleOption.Builder(clientId).build();
        GetCredentialRequest request = new GetCredentialRequest.Builder().addCredentialOption(option).build();
        CredentialManager manager = CredentialManager.create(getContext());
        manager.getCredentialAsync(
            getActivity(),
            request,
            new CancellationSignal(),
            ContextCompat.getMainExecutor(getContext()),
            new CredentialManagerCallback<GetCredentialResponse, GetCredentialException>() {
                @Override
                public void onResult(GetCredentialResponse result) {
                    Credential c = result.getCredential();
                    if (c instanceof CustomCredential && GoogleIdTokenCredential.TYPE_GOOGLE_ID_TOKEN_CREDENTIAL.equals(c.getType())) {
                        try {
                            GoogleIdTokenCredential g = GoogleIdTokenCredential.createFrom(((CustomCredential) c).getData());
                            JSObject out = new JSObject();
                            out.put("idToken", g.getIdToken());
                            call.resolve(out);
                        } catch (Exception e) {
                            call.reject("Google devolvió una respuesta que no entendemos.", "error");
                        }
                    } else {
                        call.reject("Google devolvió otro tipo de credencial.", "error");
                    }
                }

                @Override
                public void onError(@NonNull GetCredentialException e) {
                    if (e instanceof GetCredentialCancellationException) call.reject("Cancelado.", "canceled");
                    else if (e instanceof NoCredentialException) call.reject("No hay cuentas de Google en el teléfono.", "none");
                    else call.reject(e.getClass().getSimpleName(), "error");
                }
            }
        );
    }

    /** Al cerrar sesión: el sistema olvida la cuenta elegida, así la próxima vez se puede elegir otra. */
    @PluginMethod
    public void signOut(PluginCall call) {
        CredentialManager manager = CredentialManager.create(getContext());
        manager.clearCredentialStateAsync(
            new ClearCredentialStateRequest(),
            new CancellationSignal(),
            ContextCompat.getMainExecutor(getContext()),
            new CredentialManagerCallback<Void, ClearCredentialException>() {
                @Override
                public void onResult(Void result) {
                    call.resolve();
                }

                @Override
                public void onError(@NonNull ClearCredentialException e) {
                    call.resolve();
                }
            }
        );
    }
}
