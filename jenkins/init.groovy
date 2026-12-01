// Lab only: open access and one pipeline job that reads the Jenkinsfile from GitHub.
import jenkins.model.Jenkins
import hudson.plugins.git.*
import org.jenkinsci.plugins.workflow.job.WorkflowJob
import org.jenkinsci.plugins.workflow.cps.CpsScmFlowDefinition

def j = Jenkins.get()
j.setSecurityRealm(hudson.security.SecurityRealm.NO_AUTHENTICATION)
j.setAuthorizationStrategy(new hudson.security.AuthorizationStrategy.Unsecured())
j.setNumExecutors(2)

if (j.getItem('pipeline-demo') == null) {
  def scm = new GitSCM(GitSCM.createRepoList('https://github.com/samuelshine/devops-lab-7.git', null),
                       [new BranchSpec('*/main')], null, null, [])
  def job = j.createProject(WorkflowJob, 'pipeline-demo')
  job.setDefinition(new CpsScmFlowDefinition(scm, 'Jenkinsfile'))
  job.setDescription('Lab 7: build, test and deploy pipeline-demo')
}
j.save()
