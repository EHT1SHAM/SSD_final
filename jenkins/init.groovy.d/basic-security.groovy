#!groovy

import jenkins.model.*
import hudson.security.*
import jenkins.security.s2m.AdminWhitelistRule

def instance = Jenkins.getInstance()

// Create admin user
def hudsonRealm = new HudsonPrivateSecurityRealm(false)
hudsonRealm.createAccount("admin", "admin123")
instance.setSecurityRealm(hudsonRealm)

// Set authorization strategy
def strategy = new FullControlOnceLoggedInAuthorizationStrategy()
strategy.setAllowAnonymousRead(false)
instance.setAuthorizationStrategy(strategy)

// Enable agent protocols
instance.getDescriptor("jenkins.CLI").get().setEnabled(false)
instance.save()

// Configure global security
instance.getInjector().getInstance(AdminWhitelistRule.class).setMasterKillSwitch(false)

println "Jenkins security configured successfully!"